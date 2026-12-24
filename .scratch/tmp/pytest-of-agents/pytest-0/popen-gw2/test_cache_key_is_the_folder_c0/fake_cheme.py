
import json, os, sys
from pathlib import Path
if sys.argv[1:] == ["--version"]:
    print(os.environ.get("FAKE_CHEME_VERSION", "cheme-as-code 0.0.0"))
    sys.exit(0)
with open(os.environ["FAKE_CHEME_LOG"], "a") as log:
    log.write(json.dumps(sys.argv[1:]) + "\n")
target = Path(sys.argv[2])
target.mkdir(parents=True, exist_ok=True)
(target / "manifest.json").write_text(json.dumps({"tool": os.environ.get("FAKE_CHEME_VERSION")}))
print("1 responses written")
