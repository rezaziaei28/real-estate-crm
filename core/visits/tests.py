from django.test import TestCase
from django.contrib.auth import get_user_model

from visits.models import Visit
from customers.models import Customer
from properties.models import Property

# Create your tests here.

User = get_user_model()


class VisitModelTest(TestCase):
      def setUp(self):
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.customer = Customer.objects.create(
                  agent=self.user,
                  first_name='علی',
                  last_name='علیانی',
                  phone_number='09663213221',
            )
            self.prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان نیاوران',
                  area=120,
                  price=12000000000,
                  address='تهران',
            )

      def test_create_visit(self):
            visit = Visit.objects.create(
                  agent=self.user,
                  customer=self.customer,
                  property=self.prop,
                  visit_date='2026-12-30',
                  visit_time='10:00',
            )
            self.assertEqual(visit.status, 'scheduled')
            self.assertEqual(str(visit), f"Visit for {self.prop.title} by {self.customer.last_name}")