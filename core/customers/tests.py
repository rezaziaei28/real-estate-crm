from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

from customers.models import Customer
# Create your tests here.

User = get_user_model()


class CustomerModelTest(TestCase):
      def setUp(self):
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')

      def test_create_customer(self):
            customer = Customer.objects.create(
                  agent=self.user,
                  first_name='علی',
                  last_name='علیانی',
                  phone_number='09663213221',
                  customer_type='buyer',
                  budget='8-12 Billion',
                  preferred_area='نیاوران',
            )
            self.assertEqual(customer.first_name, 'علی')
            self.assertEqual(str(customer), 'علی علیانی')

      def test_customer_defaults(self):
            customer = Customer.objects.create(
                  agent=self.user,
                  first_name='علی',
                  last_name='رضایی',
                  phone_number='09123456789',
            )
            self.assertEqual(customer.customer_type, 'buyer')
            self.assertEqual(customer.status, 'active')


class CustomerAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.other_user = User.objects.create_user(phone_number='09120000000', password='test123')
            self.client.force_authenticate(user=self.user)

            self.customer = Customer.objects.create(
                  agent=self.user,
                  first_name='علی',
                  last_name='علیانی',
                  phone_number='09663213221',
                  customer_type='buyer',
            )
            self.other_customer = Customer.objects.create(
                  agent=self.other_user,
                  first_name='حسن',
                  last_name='احمدی',
                  phone_number='09120000000',
                  customer_type='seller',
                  status='pending',
            )

      def test_list_only_own_customers(self):
            res = self.client.get('/customers/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)
            self.assertEqual(res.data[0]['first_name'], 'علی')

      def test_create_customer(self):
            res = self.client.post('/customers/api/v1/', {
                  'first_name': 'حسن',
                  'last_name': 'احمدی',
                  'phone_number': '09121111111',
                  'customer_type': 'seller',
            }, format='json')
            self.assertEqual(res.status_code, status.HTTP_201_CREATED)
            self.assertEqual(res.data['agent'], self.user.id)

      def test_search_filter(self):
            res = self.client.get('/customers/api/v1/?search=علیانی')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_customer_type_filter(self):
            res = self.client.get('/customers/api/v1/?customer_type=buyer')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_status_filter(self):
            res = self.client.get('/customers/api/v1/?status=active')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_customer_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.get('/customers/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)