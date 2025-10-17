import logging
import unittest
from tests.factories import ProductFactory  
from service.models import Product         

class TestProductModel(unittest.TestCase):
    

    def test_find_by_category(self):
       
      
        products = ProductFactory.create_batch(10)
        for product in products:
            product.create()

        category = products[0].category

        # Count how many products share that category
        expected_count = len([p for p in products if p.category == category])

        # Call the model's find_by_category() method
        found = Product.find_by_category(category)

        # Convert found results to list (useful if it's a query object)
        found_list = list(found)

        # Assert the number of found products matches the expected count
        self.assertEqual(len(found_list), expected_count)

        # Ensure all found products have the expected category
        for product in found_list:
            self.assertEqual(product.category, category)
            logging.debug(f"Found product: {product.name}, Category: {product.category}")
