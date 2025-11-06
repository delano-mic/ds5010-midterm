import copy
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

from app.strategies.utils.combination_matrix import CombinationMatrix
from app.inventory.warehouse import Warehouse
from app.roasting.blend import Blend
from app.roasting.roaster_work_order import RoasterWorkOrder
from app.strategies.production_strategy import ProductionStrategy

class IncomeFocusedStrategy(ProductionStrategy):
    """
    Strategy class for maximizing profit from making blends.
    
    This class determines the optimal combination of blends to produce
    given warehouse inventory constraints to maximize total revenue.
    
    Attributes:
        warehouse (Warehouse): The warehouse containing available resources
        blends (list): List of available Blend objects to consider
    """
    
    def __init__(self, warehouse: Warehouse, blends: list[Blend]):
        """
        Initialize the IncomeFocusedStrategy with a warehouse and available blends.
        
        Args:
            warehouse (Warehouse): The warehouse with available inventory
            blends (list): List of Blend objects that can be produced
        
        Raises:
            ValueError: If warehouse is None
            ValueError: If blends list is empty
        """
        super().__init__(warehouse, blends)
    
    def optimize_production(self, batch_size: float):
        """
        Determine the optimal production strategy to maximize revenue.
        
        This method generates all possible combinations of blends and batches
        to find the one that generates the most total revenue.
        
        Args:
            batch_size (float): The size of each batch (in lbs)
        
        Returns:
            list: List of three RoasterWorkOrder objects, one for each blend,
                containing the optimized number of batches to produce
        """
        # Knowing the maximum number of each batch that can be supported by the 
        # current inventory helps us determine the combination matrix
        maxBatchesBlend1 = self.warehouse.get_max_batches(self.blends[0], batch_size)
        maxBatchesBlend2 = self.warehouse.get_max_batches(self.blends[1], batch_size)
        maxBatchesBlend3 = self.warehouse.get_max_batches(self.blends[2], batch_size)

        print(f"""
        Optimizing production for batch size: {batch_size}
        Warehouse inventory: {self.warehouse}
        Blends:
            -- {self.blends[0]}
            -- {self.blends[1]}
            -- {self.blends[2]}

        Maximum batches supported by the current warehouse inventory:
            -- {maxBatchesBlend1} batches of {self.blends[0].name}
            -- {maxBatchesBlend2} batches of {self.blends[1].name}
            -- {maxBatchesBlend3} batches of {self.blends[2].name}
        """)
        # Create all possible combinations of blends and batches
        combinationMatrix = CombinationMatrix(
            maxBatchesBlend1, 
            maxBatchesBlend2, 
            maxBatchesBlend3)

        all_combinations = combinationMatrix.generate_combinations_generator()
        total_combinations = combinationMatrix.get_total_combinations()
        print(f"Total possible combinations: {total_combinations}")
        maxIncome = 0
        bestComination = None
        for index, combination in enumerate(all_combinations):
            if index % 1000 == 0:
                print(f"Processing combination {index}/{total_combinations}")
            # Create a deep copy of the warehouse to manipulate without affecting the original. This way we can simulate modifying the inventory.
            warehouse_copy = copy.deepcopy(self.warehouse)

            try:
                warehouse_copy.remove_resources(self.blends[0], combination[0], batch_size)
                warehouse_copy.remove_resources(self.blends[1], combination[1], batch_size)
                warehouse_copy.remove_resources(self.blends[2], combination[2], batch_size)
            except ValueError as e:
                # print("The Warehouse cannot support this combination of blends and batches", e)
                continue

            blend1Income = combination[0] * batch_size * self.blends[0].retail_price
            blend2Income = combination[1] * batch_size * self.blends[1].retail_price
            blend3Income = combination[2] * batch_size * self.blends[2].retail_price
            income = blend1Income + blend2Income + blend3Income
            if income > maxIncome:
                maxIncome = income
                bestComination = combination

        # If no valid combination was found, default to 0 batches for all blends
        if bestComination is None:
            bestComination = (0, 0, 0)
            print("No valid combination found. Defaulting to 0 batches for all blends.")
        else:
            final_warehouse_simulation = copy.deepcopy(self.warehouse)
            final_warehouse_simulation.remove_resources(self.blends[0], bestComination[0], batch_size)
            final_warehouse_simulation.remove_resources(self.blends[1], bestComination[1], batch_size)
            final_warehouse_simulation.remove_resources(self.blends[2], bestComination[2], batch_size)
            print(f"""
            Best combination:
                {self.blends[0].name}: {bestComination[0]} batches of {batch_size} lbs. Income: ${bestComination[0] * batch_size * self.blends[0].retail_price:.2f}
                {self.blends[1].name}: {bestComination[1]} batches of {batch_size} lbs. Income: ${bestComination[1] * batch_size * self.blends[1].retail_price:.2f}
                {self.blends[2].name}: {bestComination[2]} batches of {batch_size} lbs. Income: ${bestComination[2] * batch_size * self.blends[2].retail_price:.2f}
            
            Total Income: ${maxIncome:.2f}
            Remaining Inventory: {final_warehouse_simulation.list_all_inventory()}
            """)
        
        roastOrder1 = RoasterWorkOrder(self.blends[0], bestComination[0], batch_size)
        roastOrder2 = RoasterWorkOrder(self.blends[1], bestComination[1], batch_size)
        roastOrder3 = RoasterWorkOrder(self.blends[2], bestComination[2], batch_size)

        return [roastOrder1, roastOrder2, roastOrder3]
    
    def __str__(self):
        """String representation of the IncomeStrategy."""
        blend_names = [blend.name for blend in self.blends]
        return f"IncomeStrategy(warehouse={self.warehouse}, blends={blend_names})"
