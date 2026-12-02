import json
with open("knownlist.json", "r") as f:
    data = json.load(f)

print(data.keys())