class Resource:
    """
    Represents a coffee bean resource with origin and inventory tracking.
    
    Attributes:
        origin (str): The origin of the coffee bean (e.g., 'Ethiopia', 'Honduras', 'Rwanda')
        quantity (float): The current quantity of beans in inventory (in lbs)
    """
    
    def __init__(self, origin: str, quantity: float): # We don't really neeed this to be a float since all of our quantities are in whole numbers. But...
        """
        Initialize a Resource with an origin and initial quantity.
        
        Args:
            origin (str): The origin of the coffee bean
            quantity (float): Initial quantity in inventory (in lbs)
        
        Raises:
            ValueError: If quantity is negative
            ValueError: If origin is None or empty string
        """
        if quantity < 0:
            raise ValueError("Quantity cannot be negative") # When we're adjusting inveitory make sure that we don't allow the resource to go below 0.

        if origin is None or origin == "":
            raise ValueError("Origin cannot be None")
        
        self.origin = origin
        self.quantity = quantity
    
    def reduce_inventory(self, amount: float):
        """
        Reduce the inventory by a specified amount.
        
        Args:
            amount (float): Amount to remove from inventory (in lbs)
        
        Raises:
            ValueError: If amount is negative or exceeds current inventory
        """
        if amount < 0:
            raise ValueError("Amount to reduce must be non-negative")
        
        if amount > self.quantity:
            raise ValueError(f"Cannot reduce inventory by {amount} lbs. Only {self.quantity} lbs available.")
        
        self.quantity -= amount
    
    def check_inventory(self):
        """
        Get the current state of the inventory.
        
        Returns:
            dict: Dictionary containing origin and current quantity
        """
        return {
            'origin': self.origin,
            'quantity': self.quantity
        }
    
    def __str__(self):
        return f"Resource(origin='{self.origin}', quantity={self.quantity} lbs)"
