from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status


from properties.models import Property, PropertyImage
# Create your tests here.

User = get_user_model()

class PropertyModelTest(TestCase):
      def setUp(self):
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')

      def test_create_property(self):
            prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان نیاوران',
                  deal_type='sale',
                  property_type='apartment',
                  area=120,
                  rooms=3,
                  floor=4,
                  price=12000000000,
                  address='تهران، نیاوران',
            )
            self.assertEqual(prop.title, 'آپارتمان نیاوران')
            self.assertTrue(prop.is_active)
            self.assertEqual(str(prop), 'آپارتمان نیاوران')

      def test_property_defaults(self):
            prop = Property.objects.create(
                  agent=self.user,
                  title='ویلا',
                  area=200,
                  price=50000000000,
                  address='شمال',
            )
            self.assertEqual(prop.deal_type, 'sale')
            self.assertEqual(prop.property_type, 'apartment')
            self.assertEqual(prop.rooms, 0)
            self.assertEqual(prop.floor, 0)

      def test_property_image_str(self):
            prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان',
                  area=100,
                  price=10000000000,
                  address='تهران',
            )
            img = PropertyImage.objects.create(property=prop, image='properties/test.jpg')
            self.assertEqual(str(img), 'Image for آپارتمان')

class PropertyAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.other_user = User.objects.create_user(phone_number='09120000000', password='test123')
            self.client.force_authenticate(user=self.user)

            self.prop = Property.objects.create(
                  agent=self.user,
                  title='آپارتمان نیاوران',
                  deal_type='sale',
                  property_type='apartment',
                  area=120,
                  rooms=3,
                  floor=4,
                  price=12000000000,
                  address='تهران، نیاوران',
            )
            self.other_prop = Property.objects.create(
                  agent=self.other_user,
                  title='ویلا شمال',
                  area=200,
                  price=50000000000,
                  address='شمال',
            )

      def test_list_only_own_properties(self):
            res = self.client.get('/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)
            self.assertEqual(res.data[0]['title'], 'آپارتمان نیاوران')

      def test_create_property(self):
            res = self.client.post('/api/v1/', {
                  'title': 'آپارتمان جدید',
                  'deal_type': 'rent',
                  'property_type': 'apartment',
                  'area': 80,
                  'rooms': 2,
                  'floor': 1,
                  'price': 5000000,
                  'address': 'تهران',
            }, format='json')
            self.assertEqual(res.status_code, status.HTTP_201_CREATED)
            self.assertEqual(res.data['agent'], self.user.id)

      def test_search_filter(self):
            res = self.client.get('/api/v1/?search=نیاوران')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_deal_type_filter(self):
            res = self.client.get('/api/v1/?deal_type=sale')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(len(res.data), 1)

      def test_property_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.get('/api/v1/')
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)