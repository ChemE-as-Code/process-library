
import json, os, sys
from pathlib import Path
if sys.argv[1:] == ["--version"]:
    print(os.environ.get("FAKE_CHEME_VERSION", "cheme-as-code 0.0.0"))
    sys.exit(0)
with open(os.environ["FAKE_CHEME_LOG"], "a") as log:
    log.write(json.dumps([os.getcwd(), *sys.argv[1:]]) + "\n")
Path(sys.argv[sys.argv.index("-o") + 1]).write_text("<svg/>")
