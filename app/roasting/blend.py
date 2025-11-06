import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.inventory.resource import Resource

class Blend:
    """
    Represents a coffee blend with specific resource proportions and pricing.
    
    Attributes:
        name (str): The name of the blend
        recipe (list): List of tuples (Resource, proportion) where proportion is a percentage
        retail_price (float): The retail price per unit of the blend
    """
    
    def __init__(self, name: str, recipe: list[tuple[Resource, float]], retail_price: float):
        """
        Initialize a Blend with a name, recipe, and retail price.
        
        Args:
            name (str): The name of the blend
            recipe (list): List of tuples (Resource, proportion) where proportion is a percentage
                          (e.g., [(resource1, 40), (resource2, 60)])
                          Proportions should be percentages that sum to 100
            retail_price (float): The retail price per unit
        
        Raises:
            ValueError: If name is None or empty
            ValueError: If recipe is empty
            ValueError: If proportions don't sum to 100
            ValueError: If retail_price is negative
        """
        if name is None or name == "":
            raise ValueError("Blend name cannot be None or empty")
        
        if not recipe:
            raise ValueError("Recipe cannot be empty")
        
        # Make sure that recipe proportions sum to 100 nby iterating over the dict
        total_proportion = sum(proportion for _, proportion in recipe) # We don't need the resource here
        if abs(total_proportion - 100) != 0:
            raise ValueError(f"Recipe proportions must = 100, got {total_proportion}")
        
        if retail_price < 0:
            raise ValueError("Retail price cannot be negative")
        
        self.name = name
        self.recipe = recipe
        self.retail_price = retail_price
    
    def get_required_resources(self, batch_size: float):
        """
        Calculate the amount of each resource needed for a given batch size.
        
        Args:
            batch_size (float): The total amount of blend to produce (in lbs)
        
        Returns:
            dict: Dictionary mapping Resource objects to required amounts (in lbs)
                  Example: {<Resource obj1>: 40.0, <Resource obj2>: 60.0} for a 100 lb batch
        """
        return {resource: (proportion / 100) * batch_size # Can handle any batch size
                for resource, proportion in self.recipe}
    
    def __str__(self):
        recipe_str = ", ".join([f"{resource.origin}: {proportion}%" 
                                for resource, proportion in self.recipe])
        return f"Blend(name='{self.name}', recipe=[{recipe_str}], price=${self.retail_price:.2f})"
    
    def __repr__(self):
        """TILthat this is used so that you can print an object without having it print the mem location of the object."""
        recipe_str = ", ".join([f"{resource.origin}: {proportion}%" 
                                for resource, proportion in self.recipe])
        return f"Blend(name='{self.name}', recipe=[{recipe_str}], price=${self.retail_price:.2f})"
