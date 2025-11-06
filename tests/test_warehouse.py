import unittest
import sys
import os

# Cannot import outside of the tests folder without this...
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.inventory.warehouse import Warehouse
from app.inventory.resource import Resource
from app.roasting.blend import Blend


class TestWarehouseInitialization(unittest.TestCase):
    
    def test_warehouse_initialization(self):
        warehouse = Warehouse()
        self.assertIsInstance(warehouse.resources, dict)
        self.assertEqual(len(warehouse.resources), 0)
    
    def test_warehouse_resources_is_empty_dict(self):
        warehouse = Warehouse()
        self.assertEqual(warehouse.resources, {})


class TestAddResource(unittest.TestCase):
    
    def setUp(self):
        self.warehouse = Warehouse()
    
    def test_add_single_resource(self):
        resource = Resource("Ethiopia", 100.0)
        self.warehouse.add_resource(resource)
        
        self.assertEqual(len(self.warehouse.resources), 1)
        self.assertIn("Ethiopia", self.warehouse.resources)
        self.assertEqual(self.warehouse.resources["Ethiopia"].quantity, 100.0)
    
    def test_add_multiple_different_resources(self):
        resource1 = Resource("Ethiopia", 100.0)
        resource2 = Resource("Honduras", 150.0)
        resource3 = Resource("Rwanda", 75.0)
        
        self.warehouse.add_resource(resource1)
        self.warehouse.add_resource(resource2)
        self.warehouse.add_resource(resource3)
        
        self.assertEqual(len(self.warehouse.resources), 3)
        self.assertIn("Ethiopia", self.warehouse.resources)
        self.assertIn("Honduras", self.warehouse.resources)
        self.assertIn("Rwanda", self.warehouse.resources)

        self.assertEqual(self.warehouse.resources["Ethiopia"].quantity, 100.0)
        self.assertEqual(self.warehouse.resources["Honduras"].quantity, 150.0)
        self.assertEqual(self.warehouse.resources["Rwanda"].quantity, 75.0)
    
    def test_add_resource_with_zero_quantity(self):
        resource = Resource("Ethiopia", 0.0)
        self.warehouse.add_resource(resource)
        
        self.assertEqual(len(self.warehouse.resources), 1)
        self.assertEqual(self.warehouse.resources["Ethiopia"].quantity, 0.0)

class TestListAllInventory(unittest.TestCase):
    
    def test_list_all_inventory_returns_correct_structure(self):
        warehouse = Warehouse()
        warehouse.add_resource(Resource("Ethiopia", 100.0))
        
        inventory = warehouse.list_all_inventory()
        
        self.assertIsInstance(inventory, list)
        self.assertIsInstance(inventory[0], dict)
        self.assertIn('origin', inventory[0])
        self.assertIn('quantity', inventory[0])


class TestGetInventoryByOrigin(unittest.TestCase):
    
    def setUp(self):
        self.warehouse = Warehouse()
        self.warehouse.add_resource(Resource("Ethiopia", 100.0))
        self.warehouse.add_resource(Resource("Honduras", 150.0))
    
    def test_get_inventory_existing_origin(self):
        inventory = self.warehouse.get_inventory_by_origin("Ethiopia")
        
        self.assertIsNotNone(inventory)
        self.assertEqual(inventory['origin'], "Ethiopia")
        self.assertEqual(inventory['quantity'], 100.0)
    
    def test_get_inventory_non_existing_origin(self):
        inventory = self.warehouse.get_inventory_by_origin("Rwanda")
        
        self.assertIsNone(inventory)
    
    def test_get_inventory_empty_warehouse(self):
        warehouse = Warehouse()
        inventory = warehouse.get_inventory_by_origin("Ethiopia")
        
        self.assertIsNone(inventory)
    
    def test_get_inventory_returns_current_state(self):
        # Reduce inventory
        self.warehouse.resources["Ethiopia"].reduce_inventory(30.0)
        
        inventory = self.warehouse.get_inventory_by_origin("Ethiopia")
        
        self.assertEqual(inventory['quantity'], 70.0)


class TestGetMaxBatches(unittest.TestCase):
    
    def setUp(self):
        self.warehouse = Warehouse()
        self.ethiopia = Resource("Ethiopia", 100.0)
        self.honduras = Resource("Honduras", 150.0)
        self.warehouse.add_resource(self.ethiopia)
        self.warehouse.add_resource(self.honduras)
        
        # Create a blend: 40% Ethiopia, 60% Honduras
        self.blend = Blend("Blend 1", [(self.ethiopia, 40), (self.honduras, 60)], 15)
    
    def test_get_max_batches_basic(self):
        # For 100 lbs batch we need 40 lbs Ethiopia, 60 lbs Honduras
        # Ethiopia = 2.5 batches
        # Honduras = 2.5 batches
        # Min = 2 complete batches
        result = self.warehouse.get_max_batches(self.blend, 100)
        self.assertEqual(result, 2)

if __name__ == '__main__':
    unittest.main()
