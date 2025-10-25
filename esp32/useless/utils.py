import json

def charger_config():
    with open("/sd/config.json", "r") as f:
        return json.load(f)