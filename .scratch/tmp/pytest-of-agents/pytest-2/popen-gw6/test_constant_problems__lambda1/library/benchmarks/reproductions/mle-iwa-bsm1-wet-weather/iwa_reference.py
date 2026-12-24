"""Load pinned public BSM1 inputs and execute the original IWA C callbacks."""

import functools
import operator
import os
import re
import shlex
import subprocess
import sys
from ctypes import CDLL
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
from numpy.ctypeslib import ndpointer
from scipy.integrate import solve_ivp
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
GRID = np.arange(14 * 96 + 1) / 96
COMPONENTS = (
    "S_I",
    "S_S",
    "X_I",
    "X_S",
    "X_BH",
    "X_BA",
    "X_P",
    "S_O",
    "S_NO",
    "S_NH",
    "S_ND",
    "X_ND",
    "S_ALK",
)
FIELDS = ("flow_m3_d", "COD_mg_L", "TN_mg_N_L", "NH_mg_N_L", "TSS_mg_L")
FLOWS = (55338.0, 18446.0, 385.0)
CASES = ("dry", "rain", "storm")


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def public_file(record, cache, supplied=None):
    path = Path(supplied) if supplied is not None else cache / record["name"]
    if supplied is None and not path.exists():
        with urlopen(record["url"], timeout=90) as response:
            contents = response.read()
        if sha256(contents).hexdigest() != record["sha256"]:
            raise ValueError(f"Download checksum differs for {path.name}")
        path.write_bytes(contents)
    if digest(path) != record["sha256"]:
        raise ValueError(f"Input checksum differs for {path}")
    return path


def load_inputs(archive, public_text):
    with ZipFile(archive) as z:
        prefix = "BSM1_R2019b/"
        mats = {
            key: loadmat(BytesIO(z.read(prefix + key + "influent.mat")))[
                key.upper() + "INFLUENT"
            ]
            for key in (*CASES, "const")
        }
        asm = z.read(prefix + "openloop/olasm1init.m").decode("latin-1")
        settler = z.read(prefix + "openloop/olsettler1dinit.m").decode("latin-1")
    feed = np.ascontiguousarray(mats.pop("const")[0, 1:])
    values = {}
    for key, matrix in mats.items():
        if matrix.shape != (1344, 16):
            raise ValueError(f"Invalid native input matrix for {key}")
        np.testing.assert_allclose(matrix[:, 0], GRID[:-1], atol=5e-7, rtol=0)
        if key in public_text:
            table = np.loadtxt(public_text[key], skiprows=1)
            np.testing.assert_allclose(table[:, 0], GRID, rtol=0, atol=5e-7)
            if key == "dry":
                data = table
            else:
                data = np.vstack((matrix[:, [0, *range(1, 14), 15]], table[-1]))
        else:
            data = matrix[:, [0, *range(1, 14), 15]]
            data = np.vstack((data, data[-1]))
        conc = data[:, 1:14]
        q = data[:, -1]
        tss = 0.75 * np.sum(data[:, 3:8], axis=1)
        values[key] = np.column_stack((conc, tss, q))

    def number(script, key):
        return float(
            re.search(rf"(?m)^\s*{re.escape(key)}\s*=\s*([-\d.eE+]+);", script)[1]
        )

    tanks = [{key: number(asm, f"{key}{i}") for key in COMPONENTS} for i in range(1, 6)]
    raw_layers = {
        name: [number(settler, f"{name}_{i}") for i in range(1, 11)]
        for name in ("TSS", "SI", "SS", "SO", "SNO", "SNH", "SND", "SALK")
    }
    delay = [number(asm, f"{key}_ASin") for key in (*COMPONENTS, "TSS")] + [92230.0]
    state = np.array(
        [x for t in tanks for x in t.values()]
        + functools.reduce(operator.iadd, raw_layers.values(), [])
        + delay
    )
    if state.size != 160:
        raise ValueError("Unexpected reference state layout")
    return feed, values, tanks, raw_layers, state


def interpolate(data):
    delta = 96 * np.diff(data, axis=0)

    def value(t):
        i = min(max(0, int(t * 96)), len(delta) - 1)
        return data[i] + delta[i] * (t - GRID[i])

    return value, delta


def callback(text, name, prefix):
    match = re.search(rf"static void {name}\([^\n]+\)\s*{{", text)
    if match is None:
        raise ValueError(f"Missing IWA callback {prefix}/{name}")
    depth = 1
    for token in re.finditer(r"/\*[\s\S]*?\*/|//[^\n]*|[{}]", text[match.end() :]):
        depth += (token.group() == "{") - (token.group() == "}")
        if depth == 0:
            return text[match.start() : match.end() + token.end()].replace(
                name, prefix + "_" + name, 1
            )
    raise ValueError(f"Unbalanced IWA callback {prefix}/{name}")


def build_reference(archive, directory, cc):
    directory.mkdir()
    parts = [
        (
            "#include <math.h>\n"
            "typedef struct { double *args[5]; } SimStruct;\n"
            "#define ssGetArg(s, i) ((s)->args[i])\n"
            "#define mxGetPr(p) (p)\n"
        )
    ]
    with ZipFile(archive) as source:
        for file, prefix in (
            ("asm1.c", "asm"),
            ("settler1dv4.c", "settler"),
            ("hyddelayv3.c", "delay"),
        ):
            text = source.read("BSM1_R2019b/" + file).decode("latin-1")
            macros = re.findall(r"(?m)^#define\s+(\w+)\s+ssGetArg\([^\n]+", text)
            parts.extend(re.findall(r"(?m)^#define\s+\w+\s+ssGetArg\([^\n]+", text))
            parts.extend(
                callback(text, name, prefix)
                for name in ("mdlOutputs", "mdlDerivatives")
            )
            parts.extend(f"#undef {macro}" for macro in macros)
    parts.append((HERE / "iwa_driver.c").read_text())
    c = directory / "runtime_iwa_callbacks.c"
    c.write_text("\n\n".join(parts) + "\n")
    if os.name == "nt":
        flags, name = ["-shared"], "iwa.dll"
    elif sys.platform == "darwin":
        flags, name = ["-dynamiclib", "-fPIC"], "iwa.dylib"
    else:
        flags, name = ["-shared", "-fPIC"], "iwa.so"
    out = directory / name
    executable = [cc] if Path(cc).is_file() else shlex.split(cc)
    subprocess.run(
        [*executable, "-O2", *flags, str(c), "-o", str(out), "-lm"], check=True
    )
    return out


def write_case(out, key, engine, time, states, values):
    directory = out / key / engine
    directory.mkdir(parents=True)
    np.savez_compressed(directory / "states.npz", day=time, states=states)
    np.savetxt(
        directory / "timeseries.csv",
        np.column_stack((time, values)),
        delimiter=",",
        header="day," + ",".join(FIELDS),
        comments="",
        fmt="%.16g",
    )


def indicator_components(z, flow):
    si, ss, xi, xs, xbh, xba, xp, _, sno, snh, snd, xnd, _ = z
    return (
        flow,
        si + ss + xi + xs + xbh + xba + xp,
        sno + snh + snd + xnd + 0.08 * (xbh + xba) + 0.06 * (xp + xi),
        snh,
        0.75 * (xi + xs + xbh + xba + xp),
    )


def run_reference(dll_path, out, init, cases):
    const, weather, _, _, seed = init
    dll = CDLL(str(dll_path))
    pointer = ndpointer(dtype=np.float64, ndim=1, flags="C_CONTIGUOUS")
    dll.iwa_derivatives.argtypes = (pointer, pointer, pointer)
    dll.iwa_effluent.argtypes = (pointer, pointer)
    dll.iwa_derivatives.restype = dll.iwa_effluent.restype = None

    def simulate(initial, duration, inflow, samples=None):
        def rhs(t, state):
            dy = np.empty_like(state)
            dll.iwa_derivatives(state, inflow(t), dy)
            return dy

        result = solve_ivp(
            rhs,
            (0, duration),
            initial.copy(),
            method="LSODA",
            rtol=1e-7,
            atol=1e-8,
            max_step=1 if duration == 150 else 1 / 192,
            t_eval=samples,
        )
        if (
            not result.success
            or result.t[-1] != duration
            or not np.isfinite(result.y).all()
        ):
            raise RuntimeError(result.message)
        print(f"IWA: {duration} days complete", flush=True)
        return result.y

    steady = simulate(seed, 150, lambda t: const)[:, -1]
    warm = simulate(steady, 14, interpolate(weather["dry"])[0])[:, -1]
    for key in cases:
        states = simulate(warm, 14, interpolate(weather[key])[0], GRID)
        rows = []
        for state in states.T:
            z = np.empty(15)
            dll.iwa_effluent(np.ascontiguousarray(state), z)
            row = list(indicator_components(z[:13], z[-1]))
            row[-1] = z[13]
            rows.append(row)
        write_case(out, key, "reference", GRID, states, rows)
