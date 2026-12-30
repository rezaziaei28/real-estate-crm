from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

from properties.models import Property
from customers.models import Customer
from visits.models import Visit

# Create your tests here.

User = get_user_model()

class ReportStatsAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.other_user = User.objects.create_user(phone_number='09120000000', password='test123')
            self.client.force_authenticate(user=self.user)

            self.prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان نیاوران',
                  area=120,
                  price=12000000000,
                  address='تهران',
            )
            self.customer = Customer.objects.create(
                  agent=self.user,
                  first_name='علی',
                  last_name='علیانی',
                  phone_number='09663213221',
            )
            self.visit = Visit.objects.create(
                  agent=self.user,
                  customer=self.customer,
                  property=self.prop,
                  visit_date='2026-12-30',
                  visit_time='10:00',
            )

            # other user data should not appear in stats
            Property.objects.create(
                  agent=self.other_user,
                  title='ویلا شمال',
                  area=200,
                  price=50000000000,
                  address='شمال',
            )
            Customer.objects.create(
                  agent=self.other_user,
                  first_name='حسن',
                  last_name='احمدی',
                  phone_number='09120000000',
            )

      def test_stats_returns_correct_counts(self):
            res = self.client.get('/reports/api/v1/stats/')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(res.data['total_properties'], 1)
            self.assertEqual(res.data['total_customers'], 1)
            self.assertEqual(res.data['total_visits'], 1)

      def test_stats_only_returns_own_data(self):
            res = self.client.get('/reports/api/v1/stats/')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data['properties_by_month']), 1)
            self.assertEqual(len(res.data['visits_by_month']), 1)

      def test_stats_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.get('/reports/api/v1/stats/')
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)