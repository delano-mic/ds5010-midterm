import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.roasting.blend import Blend


class RoasterWorkOrder:
    """
    Represents a work order for roasting a specific blend.
    
    This class keeps track of which blend to roast, how many batches
    to produce, and the size of each batch.
    
    Attributes:
        blend (Blend): The blend to be roasted
        num_batches (int): The number of batches to roast
        batch_size (float): The size of each batch in pounds
    """
    
    def __init__(self, blend: Blend, num_batches: int, batch_size: float):
        """
        Initialize a RoasterWorkOrder.
        
        Args:
            blend (Blend): The blend to be roasted
            num_batches (int): The number of batches to roast
            batch_size (float): The size of each batch in pounds
        
        Raises:
            ValueError: If blend is None
            ValueError: If num_batches is not positive
            ValueError: If batch_size is not positive
        """
        if blend is None:
            raise ValueError("Blend cannot be None")
        
        if num_batches < 0:
            raise ValueError("Number of batches cannot be negative")
        
        if batch_size <= 0:
            raise ValueError("Batch size must be positive")
        
        self.blend = blend
        self.num_batches = num_batches
        self.batch_size = batch_size
    
    def get_total_pounds(self):
        """
        Calculate the total pounds to be produced.
        
        Returns:
            float: Total pounds (num_batches * batch_size)
        """
        return self.num_batches * self.batch_size
    
    def get_total_revenue(self):
        """
        Calculate the total revenue from this work order.
        
        Returns:
            float: Total revenue (total_pounds * retail_price)
        """
        return self.get_total_pounds() * self.blend.retail_price
    
    def get_required_resources(self):
        """
        Calculate the total resources needed for this work order.
        
        Returns:
            dict: Dictionary mapping Resource objects to required amounts (in lbs)
        """
        total_pounds = self.get_total_pounds()
        return self.blend.get_required_resources(total_pounds)
