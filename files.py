import json
from temp import data

def write_to_file() -> None:
    with open("characters.json", "w") as file:
        json.dump(data, file, indent = 4)