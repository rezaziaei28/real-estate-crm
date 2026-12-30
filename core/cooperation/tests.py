from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status

from cooperation.models import CooperationRequest
from properties.models import Property

# Create your tests here.

User = get_user_model()

class CooperationModelTest(TestCase):
      def setUp(self):
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.other_user = User.objects.create_user(phone_number='09120000000', password='test123')
            self.prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان نیاوران',
                  area=120,
                  price=12000000000,
                  address='تهران',
            )

      def test_create_cooperation(self):
            coop = CooperationRequest.objects.create(
                  property=self.prop,
                  requester=self.other_user,
                  owner=self.user,
                  message='برای همکاری',
                  contact_phone='09120000000',
            )
            self.assertEqual(coop.status, 'pending')
            self.assertEqual(str(coop), f"Cooperation for {self.prop.title} - pending")

      def test_cooperation_owner_nullable(self):
            coop = CooperationRequest.objects.create(
                  property=self.prop,
                  requester=self.other_user,
                  owner=None,
            )
            self.assertIsNone(coop.owner)


class CooperationAPITest(TestCase):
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
            self.coop = CooperationRequest.objects.create(
                  property=self.prop,
                  requester=self.other_user,
                  owner=self.user,
                  message='برای همکاری',
                  contact_phone='09120000000',
            )

      def test_list_all_cooperations(self):
            res = self.client.get('/cooperation/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)
            self.assertEqual(res.data[0]['requester_phone'], '09120000000')

      def test_create_cooperation(self):
            res = self.client.post('/cooperation/api/v1/', {
                  'property': self.prop.id,
                  'message': 'درخواست همکاری',
                  'contact_phone': '09123456789',
            }, format='json')
            self.assertEqual(res.status_code, status.HTTP_201_CREATED)
            self.assertEqual(res.data['requester'], self.user.id)
            self.assertEqual(res.data['owner'], self.user.id)

      def test_search_filter(self):
            res = self.client.get('/cooperation/api/v1/?search=نیاوران')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_status_filter(self):
            res = self.client.get('/cooperation/api/v1/?status=pending')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_cooperation_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.get('/cooperation/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)