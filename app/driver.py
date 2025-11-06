import sys
import os
import json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.inventory.warehouse import Warehouse
from app.roasting.blend import Blend
from app.strategies.income_focused_strategy import IncomeFocusedStrategy
from app.inventory.resource import Resource
from app.strategies.low_waste_strategy import LowWasteStrategy
from app.utils.csv_reader import CSVReader

class Driver:
    def __init__(self):
        self.config = self._load_config()
    
    def _load_config(self):
        config_path = os.path.join(os.path.dirname(__file__), '..', 'config.json')
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Warning: Config file not found at {config_path}. Using default values.")
            return {"strategy": "low_waste", "low_waste_strategy": {"optimize_for_origin": "Honduras"}}
        except json.JSONDecodeError as e:
            print(f"Warning: Error parsing config file: {e}. Using default values.")
            return {"strategy": "low_waste", "low_waste_strategy": {"optimize_for_origin": "Honduras"}}
    
    def hydrateWarehouse(self):
        warehouse = Warehouse()
        csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'resources', 'resources.csv')
        resources = CSVReader.read_resources_from_csv(csv_path)
        for resource in resources:
            warehouse.add_resource(resource)
        
        # Create a dictionary for easy resource lookup by origin
        resource_dict = {resource.origin: resource for resource in resources}
        
        # Load blends from CSV
        recipes_csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'recipes', 'recipes.csv')
        blends = CSVReader.read_recipes_from_csv(recipes_csv_path, resource_dict)
        return warehouse, blends

    def runIncomeStrategy(self):
        warehouse, blends = self.hydrateWarehouse()

        strategy = IncomeFocusedStrategy(warehouse, blends)
        strategy.optimize_production(100.0)

    def runLowWasteStrategy(self):
        warehouse, blends = self.hydrateWarehouse()

        optimize_origin = self.config.get("low_waste_strategy", {}).get("optimize_for_origin", "Honduras")
        print(f"Using Low Waste Strategy optimized for origin: {optimize_origin}")
        strategy = LowWasteStrategy(warehouse, blends, optimize_origin)
        strategy.optimize_production(100.0)

if __name__ == "__main__":
    driver = Driver()
    strategy_type = driver.config.get("strategy", "low_waste")
    
    if strategy_type == "income":
        print("Running Income Focused Strategy...")
        driver.runIncomeStrategy()
    elif strategy_type == "low_waste":
        print("Running Low Waste Strategy...")
        driver.runLowWasteStrategy()
    else:
        print(f"Error: Unknown strategy type '{strategy_type}'. Valid options are 'income' or 'low_waste'.")
