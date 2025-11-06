import unittest
import sys
import os

# Cannot import outside of the tests folder without this...
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.roasting.blend import Blend
from app.inventory.resource import Resource


class TestBlendInitialization(unittest.TestCase):

    def setUp(self):
        self.ethiopia = Resource("Ethiopia", 100.0)
        self.honduras = Resource("Honduras", 150.0)
        self.rwanda = Resource("Rwanda", 75.0)
    
    def test_blend_initialization_valid(self):
        blend = Blend("Blunderbuss", [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 15)
        
        self.assertEqual(blend.name, "Blunderbuss")
        self.assertEqual(len(blend.recipe), 3)
        self.assertEqual(blend.retail_price, 15)
    
    def test_blend_initialization_two_resources(self):
        blend = Blend("Blunderbuss Mod", [(self.ethiopia, 85), (self.honduras, 15)], 15)
        
        self.assertEqual(blend.name, "Blunderbuss Mod")
        self.assertEqual(len(blend.recipe), 2)
        self.assertEqual(blend.retail_price, 15)
    
    def test_blend_initialization_single_resource(self):
        blend = Blend("Blunderbuss Mod", [(self.ethiopia, 100)], 15)
        
        self.assertEqual(blend.name, "Blunderbuss Mod")
        self.assertEqual(len(blend.recipe), 1)
        self.assertEqual(blend.retail_price, 15)
    
    def test_blend_initialization_zero_price(self):
        blend = Blend("Blunderbuss", [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 0.0)
        
        self.assertEqual(blend.retail_price, 0.0)
    
    def test_blend_empty_name_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Blend("", [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 15)
        
        self.assertIn("Blend name cannot be None or empty", str(context.exception))
    
    def test_blend_none_name_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Blend(None, [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 15)
        
        self.assertIn("Blend name cannot be None or empty", str(context.exception))
    
    def test_blend_empty_recipe_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Blend("Blunderbuss", [], 15)
        
        self.assertIn("Recipe cannot be empty", str(context.exception))
    
    def test_blend_proportions_not_100_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Blend("Bad Blend", [(self.ethiopia, 40), (self.honduras, 50)], 15)
        
        self.assertIn("Recipe proportions must = 100", str(context.exception))
        self.assertIn("got 90", str(context.exception))
    
    def test_blend_proportions_over_100_raises_error(self):
        with self.assertRaises(ValueError) as context:
            Blend("Bad Blend", [(self.ethiopia, 60), (self.honduras, 60)], 15)
        
        self.assertIn("Recipe proportions must = 100", str(context.exception))
        self.assertIn("got 120", str(context.exception))

class TestGetRequiredResources(unittest.TestCase):
    
    def setUp(self):
        self.ethiopia = Resource("Ethiopia", 100.0)
        self.honduras = Resource("Honduras", 150.0)
        self.rwanda = Resource("Rwanda", 75.0)
        
        self.blend = Blend("Blunderbuss", [(self.ethiopia, 60), (self.honduras, 15), (self.rwanda, 25)], 15)
    
    def test_get_required_resources_100_lbs(self):
        required = self.blend.get_required_resources(100.0)
        
        self.assertEqual(len(required), 3)
        self.assertEqual(required[self.ethiopia], 60.0)
        self.assertEqual(required[self.honduras], 15.0)
        self.assertEqual(required[self.rwanda], 25.0)

class TestBlendIntegration(unittest.TestCase):
    def test_create_and_calculate_workflow(self):
        ethiopia = Resource("Ethiopia", 100.0)
        honduras = Resource("Honduras", 150.0)
        rwanda = Resource("Rwanda", 75.0)
        
        blend = Blend("Blunderbuss", [(ethiopia, 60), (honduras, 15), (rwanda, 25)], 15)
        
        batch = blend.get_required_resources(100.0)
        
        self.assertEqual(batch[ethiopia], 60.0)
        self.assertEqual(batch[honduras], 15.0)
        self.assertEqual(batch[rwanda], 25.0)

if __name__ == '__main__':
    unittest.main()
