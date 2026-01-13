import yaml

class PumpManager:
    def __init__(self, config_path):
        with open(config_path, "r") as f:
            self.pumps = yaml.safe_load(f)["pumps"]

    def get_available_spirits(self):
        return {pump["name"] for pump in self.pumps.values()}

    def get_pump_for_spirit(self, spirit_name):
        for pump_id, pump in self.pumps.items():
            if pump["name"] == spirit_name:
                return int(pump_id)
        return None
