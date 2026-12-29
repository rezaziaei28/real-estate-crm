from django.test import TestCase
from django.contrib.auth import get_user_model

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