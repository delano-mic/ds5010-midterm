import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.inventory.resource import Resource
from app.roasting.blend import Blend

class Warehouse:
    """
    Manages an inventory of coffee bean resources.
    
    Attributes:
        resources (dict): Dictionary mapping origin names to Resource objects
    """
    
    def __init__(self):
        """Initialize an empty Warehouse."""
        self.resources = {}
    
    def add_resource(self, resource: Resource):
        """
        Add a resource to the warehouse.
        
        Args:
            resource (Resource): The resource to add
        
        Raises:
            ValueError: If a resource with the same origin already exists
        """
        if resource.origin in self.resources: # TO DO: Consider allowing this case by adding to the inventory of the existing resource
            raise ValueError(f"Resource with origin '{resource.origin}' already exists.")
        
        self.resources[resource.origin] = resource
    
    def list_all_inventory(self):
        """
        List all resources currently in the warehouse.
        
        Returns:
            list: List of dictionaries containing origin and quantity for each resource
        """
        return [resource.check_inventory() for resource in self.resources.values()]
    
    def get_inventory_by_origin(self, origin: str):
        """
        Get inventory information for a specific origin.
        
        Args:
            origin (str): The origin name to look up
        
        Returns:
            dict: Dictionary containing origin and quantity, or None if not found
        """
        if origin in self.resources:
            return self.resources[origin].check_inventory()
        return None
    
    def get_max_batches(self, blend: Blend, batch_size: float): # WE DON;T REALLY NEED A FLOAT HERE SINCE ALL OF OUR BATCH SIZES ARE WHOLE NUMBERS. BUT...
        """
        Calculate the maximum number of batches that can be made for a given blend.
        
        Args:
            blend (Blend): The blend to check
            batch_size (float): The size of each batch (in lbs)
        
        Returns:
            int: Maximum number of complete batches that can be made, or 0 if any resource is missing or has insufficient wquantity
        """
        required_resources = blend.get_required_resources(batch_size)
        
        # If any required resource is missing, return 0
        for resource in required_resources.keys():
            if resource.origin not in self.resources:
                return 0
        
        # Calculate how many complete batches each resource can support
        max_batches_per_resource = []
        for resource, required_amount in required_resources.items():
            available_quantity = self.resources[resource.origin].quantity
            
            # Avoid division by zero
            if required_amount == 0:
                continue
            
            # Calculate how many complete batches this resource can support (no partial batches)
            batches_possible = int(available_quantity / required_amount)
            max_batches_per_resource.append(batches_possible)
        
        # The limiting factor is the resource that supports the fewest batches
        if not max_batches_per_resource:
            return 0
        
        return min(max_batches_per_resource)
    
    def remove_resources(self, blend: Blend, batch_count: int, batch_size: float):
        """
        Pick resources from the warehouse for a given blend production. 
        This will destructuvely reduce warehouse resources.
        
        Args:
            blend (Blend): The blend being produced
            batch_count (int): The number of batches to produce
            batch_size (float): The size of each batch (in lbs)
        
        Raises:
            ValueError: If any required resource is not available in the warehouse
            ValueError: If there is insufficient quantity of any resource
        """
        # Calculate required resources for one batch
        required_per_batch = blend.get_required_resources(batch_size)
        
        # Check if all resources are available and have sufficient quantity
        for resource, amount_per_batch in required_per_batch.items():
            total_required = amount_per_batch * batch_count
            
            if resource.origin not in self.resources:
                raise ValueError(f"Resource '{resource.origin}' not available in warehouse")
            
            available_quantity = self.resources[resource.origin].quantity
            if available_quantity < total_required:
                raise ValueError(
                    f"Insufficient quantity of '{resource.origin}': "
                    f"required {total_required} lbs, available {available_quantity} lbs"
                )
        
        # Remove the resources
        for resource, amount_per_batch in required_per_batch.items():
            total_required = amount_per_batch * batch_count
            self.resources[resource.origin].quantity -= total_required

    def __str__(self):
        if not self.resources:
            return "Warehouse is empty"
        
        # Create a CSV of the inventory
        inventory_list = ", ".join([f"{origin}: {resource.quantity} lbs" 
                                    for origin, resource in self.resources.items()])
        return f"Warehouse({inventory_list})"
