import unittest
import sys
import os

# Cannot import outside of the tests folder without this...
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.inventory.resource import Resource

class TestResourceInitialization(unittest.TestCase):
    
    def test_valid_initialization(self):
        resource = Resource("Ethiopia", 100.0)
        self.assertEqual(resource.origin, "Ethiopia")
        self.assertEqual(resource.quantity, 100.0)
    
    def test_initialization_with_zero_quantity(self):
        resource = Resource("Ethiopia", 0.0)
        self.assertEqual(resource.origin, "Ethiopia")
        self.assertEqual(resource.quantity, 0.0)
    
    def test_initialization_negative_quantity_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Resource("Ethiopia", -10.0)
        self.assertIn("Quantity cannot be negative", str(context.exception))
    
    def test_initialization_none_origin_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Resource(None, 50.0)
        self.assertIn("Origin cannot be None", str(context.exception))
    
    def test_initialization_empty_origin_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Resource("", 50.0)
        self.assertIn("Origin cannot be None", str(context.exception))


class TestReduceInventory(unittest.TestCase):

    def setUp(self):
        """Set up a Resource instance for testing."""
        self.resource = Resource("Ethiopia", 100.0)
    
    def test_reduce_inventory_valid_amount(self):
        self.resource.reduce_inventory(30.0)
        self.assertEqual(self.resource.quantity, 70.0)
    
    def test_reduce_inventory_to_zero(self):
        self.resource.reduce_inventory(100.0)
        self.assertEqual(self.resource.quantity, 0.0)
    
    def test_reduce_inventory_multiple_times(self):
        self.resource.reduce_inventory(20.0)
        self.resource.reduce_inventory(30.0)
        self.resource.reduce_inventory(10.0)
        self.assertEqual(self.resource.quantity, 40.0)
    
    def test_reduce_inventory_negative_amount_raises_error(self):
        with self.assertRaises(ValueError) as context:
            self.resource.reduce_inventory(-10.0)
        self.assertIn("Amount to reduce must be non-negative", str(context.exception))
    
    def test_reduce_inventory_exceeds_available_raises_error(self):
        with self.assertRaises(ValueError) as context:
            self.resource.reduce_inventory(150.0)
        self.assertIn("Cannot reduce inventory by 150.0 lbs", str(context.exception))
        self.assertIn("Only 100.0 lbs available", str(context.exception))
    
    def test_reduce_inventory_zero_amount(self):
        original_quantity = self.resource.quantity
        self.resource.reduce_inventory(0.0)
        self.assertEqual(self.resource.quantity, original_quantity)


class TestCheckInventory(unittest.TestCase):
    def test_check_inventory_returns_correct_dict(self):
        resource = Resource("Ethiopia", 75.5)
        inventory = resource.check_inventory()
        
        self.assertIsInstance(inventory, dict)
        self.assertEqual(inventory['origin'], "Ethiopia")
        self.assertEqual(inventory['quantity'], 75.5)
    
    def test_check_inventory_after_reduction(self):
        resource = Resource("Ethiopia", 200.0)
        resource.reduce_inventory(50.0)
        inventory = resource.check_inventory()
        
        self.assertEqual(inventory['origin'], "Ethiopia")
        self.assertEqual(inventory['quantity'], 150.0)
    
    def test_check_inventory_zero_quantity(self):
        resource = Resource("Ethiopia", 0.0)
        inventory = resource.check_inventory()
        
        self.assertEqual(inventory['origin'], "Ethiopia")
        self.assertEqual(inventory['quantity'], 0.0)

if __name__ == '__main__':
    unittest.main()
