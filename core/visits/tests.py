from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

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



class VisitAPITest(TestCase):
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
            )
            self.prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان نیاوران',
                  area=120,
                  price=12000000000,
                  address='تهران',
            )
            self.visit = Visit.objects.create(
                  agent=self.user,
                  customer=self.customer,
                  property=self.prop,
                  visit_date='2026-12-30',
                  visit_time='10:00',
            )
            self.other_visit = Visit.objects.create(
                  agent=self.other_user,
                  customer=self.customer,
                  property=self.prop,
                  visit_date='2026-12-31',
                  visit_time='11:00',
            )

      def test_list_only_own_visits(self):
            res = self.client.get('/visits/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)
            self.assertEqual(res.data[0]['visit_time'], '10:00:00')

      def test_create_visit(self):
            res = self.client.post('/visits/api/v1/', {
                  'customer': self.customer.id,
                  'property': self.prop.id,
                  'visit_date': '2027-01-05',
                  'visit_time': '12:00',
            }, format='json')
            self.assertEqual(res.status_code, status.HTTP_201_CREATED)
            self.assertEqual(res.data['agent'], self.user.id)

      def test_search_filter(self):
            res = self.client.get('/visits/api/v1/?search=نیاوران')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_status_filter(self):
            res = self.client.get('/visits/api/v1/?status=scheduled')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_visit_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.get('/visits/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)
            