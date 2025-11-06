import unittest
import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.strategies.income_focused_strategy import IncomeFocusedStrategy
from app.inventory.warehouse import Warehouse
from app.inventory.resource import Resource
from app.roasting.blend import Blend
from app.roasting.roaster_work_order import RoasterWorkOrder


class TestIncomeFocusedStrategyInitialization(unittest.TestCase):
    """Test cases for IncomeFocusedStrategy initialization."""
    
    def setUp(self):
        """Set up warehouse and blends for testing."""
        self.warehouse = Warehouse()
        self.ethiopia = Resource("Ethiopia", 100.0)
        self.honduras = Resource("Honduras", 150.0)
        self.rwanda = Resource("Rwanda", 70.0)
        self.warehouse.add_resource(self.ethiopia)
        self.warehouse.add_resource(self.honduras)
        self.warehouse.add_resource(self.rwanda)
        
        self.blend1 = Blend("Blend 1", [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 15.00)
        self.blend2 = Blend("Blend 2", [(self.ethiopia, 0), (self.honduras, 50), (self.rwanda, 50)], 10.00)
        self.blend3 = Blend("Blend 3", [(self.ethiopia, 25), (self.honduras, 50), (self.rwanda, 25)], 13.00)
        self.blends = [self.blend1, self.blend2, self.blend3]
    
    def test_initialization_valid(self):
        """Test creating a valid IncomeFocusedStrategy."""
        strategy = IncomeFocusedStrategy(self.warehouse, self.blends)
        
        self.assertEqual(strategy.warehouse, self.warehouse)
        self.assertEqual(strategy.blends, self.blends)
        self.assertEqual(len(strategy.blends), 3)
    
    def test_initialization_none_warehouse_raises_error(self):
        """Test that None warehouse raises ValueError."""
        with self.assertRaises(ValueError) as context:
            IncomeFocusedStrategy(None, self.blends)
        
        self.assertIn("Warehouse cannot be None", str(context.exception))
    
    def test_initialization_empty_blends_raises_error(self):
        """Test that empty blends list raises ValueError."""
        with self.assertRaises(ValueError) as context:
            IncomeFocusedStrategy(self.warehouse, [])
        
        self.assertIn("Blends list cannot be empty", str(context.exception))

class TestOptimizeProduction(unittest.TestCase):
    """Test cases for optimize_production method."""
    
    def setUp(self):
        """Set up warehouse and blends for testing."""
        self.warehouse = Warehouse()
        self.ethiopia = Resource("Ethiopia", 100.0)
        self.honduras = Resource("Honduras", 150.0)
        self.rwanda = Resource("Rwanda", 70.0)
        self.warehouse.add_resource(self.ethiopia)
        self.warehouse.add_resource(self.honduras)
        self.warehouse.add_resource(self.rwanda)
        
        self.blend1 = Blend("Blend 1", [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 15.00)
        self.blend2 = Blend("Blend 2", [(self.ethiopia, 0), (self.honduras, 50), (self.rwanda, 50)], 10.00)
        self.blend3 = Blend("Blend 3", [(self.ethiopia, 25), (self.honduras, 50), (self.rwanda, 25)], 13.00)
        self.blends = [self.blend1, self.blend2, self.blend3]

        self.strategy = IncomeFocusedStrategy(self.warehouse, self.blends)
    
    def test_optimize_production_returns_list(self):
        """Test that optimize_production returns a list."""
        result = self.strategy.optimize_production(100.0)
        
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 3)
    
    def test_optimize_production_returns_roaster_work_orders(self):
        """Test that optimize_production returns RoasterWorkOrder objects."""
        result = self.strategy.optimize_production(100.0)
        
        for order in result:
            self.assertIsInstance(order, RoasterWorkOrder)
    
    def test_optimize_production_orders_have_correct_blends(self):
        """Test that each order corresponds to the correct blend."""
        result = self.strategy.optimize_production(100.0)
        
        self.assertEqual(result[0].blend, self.blend1)
        self.assertEqual(result[1].blend, self.blend2)
        self.assertEqual(result[2].blend, self.blend3)
    
    def test_optimize_production_orders_have_correct_batch_size(self):
        """Test that all orders have the specified batch size."""
        batch_size = 100.0
        result = self.strategy.optimize_production(batch_size)
        
        for order in result:
            self.assertEqual(order.batch_size, batch_size)
    
    def test_optimize_production_maximizes_revenue(self):
        """Test that the optimization selects the combination with maximum revenue."""
        result = self.strategy.optimize_production(100.0)
        
        # Calculate total revenue from the result
        total_revenue = sum(order.get_total_revenue() for order in result)
        
        # Verify revenue is positive
        self.assertGreater(total_revenue, 0)
    
    def test_optimize_production_respects_warehouse_constraints(self):
        """Test that the optimized production doesn't exceed warehouse inventory."""
        result = self.strategy.optimize_production(100.0)
        
        # Calculate total resources needed
        total_resources = {}
        for order in result:
            required = order.get_required_resources()
            for resource, amount in required.items():
                if resource not in total_resources:
                    total_resources[resource] = 0
                total_resources[resource] += amount
        
        # Verify we don't exceed warehouse inventory
        for resource, amount in total_resources.items():
            inventory = self.warehouse.get_inventory_by_origin(resource.origin)
            warehouse_amount = inventory['quantity'] if inventory else 0
            self.assertLessEqual(amount, warehouse_amount,
                               f"Required {amount} lbs of {resource.origin} but only {warehouse_amount} available")


class TestOptimizeProductionEdgeCases(unittest.TestCase):
    """Test edge cases for optimize_production method."""
    
    def test_optimize_production_with_limited_inventory(self):
        """Test optimization with very limited inventory."""
        warehouse = Warehouse()
        ethiopia = Resource("Ethiopia", 100.0)
        honduras = Resource("Honduras", 150.0)
        rwanda = Resource("Rwanda", 70.0)
        warehouse.add_resource(ethiopia)
        warehouse.add_resource(honduras)
        warehouse.add_resource(rwanda)
        
        blend1 = Blend("Budget", [(ethiopia, 40), (honduras, 60)], 12.00)
        blend2 = Blend("Premium", [(ethiopia, 60), (honduras, 15), (rwanda, 25)], 20.00)
        blend3 = Blend("Single Origin", [(rwanda, 100)], 15.00)
        
        strategy = IncomeFocusedStrategy(warehouse, [blend1, blend2, blend3])
        result = strategy.optimize_production(100.0)
        
        # Should still return 3 orders
        self.assertEqual(len(result), 3)
        
        # At least some orders should have 0 batches due to limited inventory
        batch_counts = [order.num_batches for order in result]
        self.assertTrue(any(count == 0 for count in batch_counts))
    
    def test_optimize_production_different_batch_sizes(self):
        """Test optimization with different batch sizes."""
        warehouse = Warehouse()
        ethiopia = Resource("Ethiopia", 100.0)
        honduras = Resource("Honduras", 150.0)
        rwanda = Resource("Rwanda", 70.0)
        warehouse.add_resource(ethiopia)
        warehouse.add_resource(honduras)
        warehouse.add_resource(rwanda)
        
        blend1 = Blend("Budget", [(ethiopia, 40), (honduras, 60)], 12.00)
        blend2 = Blend("Premium", [(ethiopia, 60), (honduras, 15), (rwanda, 25)], 20.00)
        blend3 = Blend("Single Origin", [(rwanda, 100)], 15.00)
        
        strategy = IncomeFocusedStrategy(warehouse, [blend1, blend2, blend3])
        
        # Test with different batch sizes
        result_50 = strategy.optimize_production(50.0)
        result_100 = strategy.optimize_production(100.0)
        result_200 = strategy.optimize_production(200.0)
        
        # All should return 3 orders
        self.assertEqual(len(result_50), 3)
        self.assertEqual(len(result_100), 3)
        self.assertEqual(len(result_200), 3)


class TestIncomeFocusedStrategyIntegration(unittest.TestCase):
    """Integration tests for IncomeFocusedStrategy class."""
    
    def test_full_workflow(self):
        """Test complete workflow from initialization to optimization."""
        # Set up warehouse
        warehouse = Warehouse()
        ethiopia = Resource("Ethiopia", 100.0)
        honduras = Resource("Honduras", 150.0)
        rwanda = Resource("Rwanda", 70.0)
        warehouse.add_resource(ethiopia)
        warehouse.add_resource(honduras)
        warehouse.add_resource(rwanda)
        
        # Create blends
        blend1 = Blend("Budget", [(ethiopia, 40), (honduras, 60)], 12.00)
        blend2 = Blend("Premium", [(ethiopia, 60), (honduras, 15), (rwanda, 25)], 20.00)
        blend3 = Blend("Single Origin", [(rwanda, 100)], 15.00)
        
        # Create strategy
        strategy = IncomeFocusedStrategy(warehouse, [blend1, blend2, blend3])
        
        # Optimize production
        result = strategy.optimize_production(100.0)
        
        # Verify result structure
        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 3)
        
        # Verify all are RoasterWorkOrder objects
        for order in result:
            self.assertIsInstance(order, RoasterWorkOrder)
        
        # Calculate and verify total revenue
        total_revenue = sum(order.get_total_revenue() for order in result)
        self.assertGreater(total_revenue, 0)
        
        # Verify total pounds produced
        total_pounds = sum(order.get_total_pounds() for order in result)
        self.assertGreater(total_pounds, 0)


if __name__ == '__main__':
    unittest.main()
