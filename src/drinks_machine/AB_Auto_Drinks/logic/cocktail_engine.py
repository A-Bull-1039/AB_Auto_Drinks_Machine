import yaml

class CocktailEngine:
    def __init__(self, cocktail_file, pump_manager):
        with open(cocktail_file, "r") as f:
            self.cocktails = yaml.safe_load(f)["cocktails"]

        self.pump_manager = pump_manager

    def get_available_cocktails(self):
        available_spirits = self.pump_manager.get_available_spirits()

        return [
            c for c in self.cocktails
            if set(c["spirits"]).issubset(available_spirits)
        ]

    def make_cocktail(self, name, pump_controller):
        cocktail = next(c for c in self.cocktails if c["name"] == name)

        # Pour spirits
        for spirit in cocktail["spirits"]:
            pump_id = self.pump_manager.get_pump_for_spirit(spirit)
            pump_controller.pour_spirit(pump_id, 40)

        return self.build_instructions(cocktail)

    def build_instructions(self, cocktail):
        return {
            "glass": cocktail.get("glass", "Any"),
            "mixers": cocktail.get("mixers", []),
            "garnish": cocktail.get("garnish", None)
        }
