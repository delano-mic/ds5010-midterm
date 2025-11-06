import csv
from app.inventory.resource import Resource
from app.roasting.blend import Blend


class CSVReader:
    
    @staticmethod # No need to instantiate this class
    def read_resources_from_csv(csv_path):
       
        resources = []
        with open(csv_path, 'r') as file:
            # Skip empty lines before reading
            lines = [line for line in file if line.strip()]
            csv_reader = csv.DictReader(lines)
            for row in csv_reader:
                origin = row['Origin']
                # Use float because it seems prudent
                quantity = float(row['Quantity'])
                resources.append(Resource(origin, quantity))
        return resources
    
    @staticmethod # No need to instantiate this class
    def read_recipes_from_csv(csv_path, resource_dict):
        blends = []
        with open(csv_path, 'r') as file:
            # Skip empty lines before reading
            lines = [line for line in file if line.strip()]
            csv_reader = csv.DictReader(lines)
            for row in csv_reader:
                name = row['Name']
                # Use float because it seems prudent
                ethiopia_pct = float(row['Ethiopia'])
                honduras_pct = float(row['Honduras'])
                rwanda_pct = float(row['Rwanda'])
                price = float(row['Price/lb'])
                
                recipe = [
                    (resource_dict['Ethiopia'], ethiopia_pct),
                    (resource_dict['Honduras'], honduras_pct),
                    (resource_dict['Rwanda'], rwanda_pct)
                ]
                blends.append(Blend(name, recipe, price))
        return blends
