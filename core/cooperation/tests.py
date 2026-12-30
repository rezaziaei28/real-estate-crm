from django.test import TestCase
from django.contrib.auth import get_user_model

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
            