from abc import ABC, abstractmethod
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.inventory.warehouse import Warehouse
from app.roasting.blend import Blend

class ProductionStrategy(ABC):
    """
    Abstract base class for production optimization strategies.
    
    This class defines the interface that all production strategies must implement.
    Concrete strategies determine how to optimize blend production based on
    different criteria (e.g., maximizing income, minimizing waste).
    
    Attributes:
        warehouse (Warehouse): The warehouse containing available resources
        blends (list): List of available Blend objects to consider
    """
    
    def __init__(self, warehouse: Warehouse, blends: list[Blend]):
        """
        Initialize the ProductionStrategy with a warehouse and available blends.
        
        Args:
            warehouse (Warehouse): The warehouse with available inventory
            blends (list): List of Blend objects that can be produced
        
        Raises:
            ValueError: If warehouse is None
            ValueError: If blends list is empty
        """
        if warehouse is None:
            raise ValueError("Warehouse cannot be None")
        
        if not blends:
            raise ValueError("Blends list cannot be empty")
        
        self.warehouse = warehouse
        self.blends = blends
    
    @abstractmethod
    def optimize_production(self, batch_size: float):
        """
        Determine the optimal production strategy.
        
        This method must be implemented by concrete strategy classes to define
        how to optimize blend production based on specific criteria.
        
        Args:
            batch_size (float): The size of each batch (in lbs)
        
        Returns:
            list: List of RoasterWorkOrder objects containing the optimized
                number of batches to produce for each blend
        """
        pass
