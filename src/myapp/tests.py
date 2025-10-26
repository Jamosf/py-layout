from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from decimal import Decimal
from .models import Category, Product


class CategoryModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Electronics",
            description="Electronic items"
        )

    def test_category_creation(self):
        self.assertEqual(self.category.name, "Electronics")
        self.assertEqual(self.category.description, "Electronic items")
        self.assertIsNotNone(self.category.created_at)

    def test_category_str(self):
        self.assertEqual(str(self.category), "Electronics")


class ProductModelTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Electronics",
            description="Electronic items"
        )
        self.product = Product.objects.create(
            name="Laptop",
            description="A powerful laptop",
            price=999.99,
            category=self.category,
            is_active=True
        )

    def test_product_creation(self):
        self.assertEqual(self.product.name, "Laptop")
        self.assertEqual(self.product.price, 999.99)
        self.assertTrue(self.product.is_active)
        self.assertEqual(self.product.category, self.category)

    def test_product_str(self):
        self.assertEqual(str(self.product), "Laptop")


class CategoryAPITest(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Electronics",
            description="Electronic items"
        )

    def test_get_categories(self):
        url = reverse('category-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_category(self):
        url = reverse('category-list')
        data = {
            'name': 'Books',
            'description': 'Various books'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Category.objects.count(), 2)
        self.assertEqual(Category.objects.get(name='Books').description, 'Various books')


class ProductAPITest(APITestCase):
    def setUp(self):
        self.category = Category.objects.create(
            name="Electronics"
        )
        self.product = Product.objects.create(
            name="Laptop",
            price=999.99,
            category=self.category
        )

    def test_get_products(self):
        url = reverse('product-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)

    def test_create_product(self):
        url = reverse('product-list')
        data = {
            'name': 'Smartphone',
            'price': '599.99',
            'category': self.category.id
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Product.objects.count(), 2)
        self.assertEqual(Product.objects.get(name='Smartphone').price, Decimal('599.99'))