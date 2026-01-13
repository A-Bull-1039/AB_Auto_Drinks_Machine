from flask import Blueprint, jsonify
from logic.pump_manager import PumpManager
from logic.pump_controller import PumpController
from logic.cocktail_engine import CocktailEngine

api = Blueprint("api", __name__)

pump_manager = PumpManager("config/pumps.yaml")
pump_controller = PumpController()
cocktail_engine = CocktailEngine(
    "data/cocktails.yaml",
    pump_manager
)

@api.route("/cocktails", methods=["GET"])
def cocktails():
    return jsonify(cocktail_engine.get_available_cocktails())

@api.route("/make/<cocktail_name>", methods=["POST"])
def make(cocktail_name):
    instructions = cocktail_engine.make_cocktail(
        cocktail_name,
        pump_controller
    )

    return {
        "status": "done",
        "cocktail": cocktail_name,
        "instructions": instructions
    }
    
@app.route("/")
def index():
    return app.send_static_file("index.html")
