import json
from colors import *
from pathlib import Path
helpDict = {
"amountwarn": True
}


DATA_DIR = Path(__file__).parent
with open(DATA_DIR / "prefs.json", "w") as f:
    json.dump(helpDict, f, indent=2)   

