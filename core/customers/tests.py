from django.test import TestCase
from django.contrib.auth import get_user_model

from customers.models import Customer
# Create your tests here.

User = get_user_model()


class CustomerModelTest(TestCase):
      def setUp(self):
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')

      def test_create_customer(self):
            customer = Customer.objects.create(
                  agent=self.user,
                  first_name='فاطمه',
                  last_name='بتوئی',
                  phone_number='09963694107',
                  customer_type='buyer',
                  budget='8-12 Billion',
                  preferred_area='نیاوران',
            )
            self.assertEqual(customer.first_name, 'فاطمه')
            self.assertEqual(str(customer), 'فاطمه بتوئی')

      def test_customer_defaults(self):
            customer = Customer.objects.create(
                  agent=self.user,
                  first_name='علی',
                  last_name='رضایی',
                  phone_number='09123456789',
            )
            self.assertEqual(customer.customer_type, 'buyer')
            self.assertEqual(customer.status, 'active')