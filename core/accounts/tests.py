from django.test import TestCase
from django.contrib.auth import get_user_model

from accounts.models import Profile, OTP

# Create your tests here.

User = get_user_model()

class UserModelTest(TestCase):
      def test_create_user_with_phone(self):
            user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.assertEqual(user.phone_number, '09123456789')
            self.assertTrue(user.check_password('test123'))

      def test_create_user_without_phone_raises(self):
            with self.assertRaises(ValueError):
                  User.objects.create_user(phone_number='', password='test123')

      def test_phone_number_is_unique(self):
            User.objects.create_user(phone_number='09123456789', password='test123')
            with self.assertRaises(Exception):
                  User.objects.create_user(phone_number='09123456789', password='test123')

      def test_create_superuser(self):
            admin = User.objects.create_superuser(phone_number='09120000000', password='admin123')
            self.assertTrue(admin.is_staff)
            self.assertTrue(admin.is_superuser)

      def test_user_str_returns_phone(self):
            user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.assertEqual(str(user), '09123456789')


class ProfileModelTest(TestCase):
      def test_profile_created_automatically(self):
            user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.assertTrue(hasattr(user, 'profile'))
            self.assertIsInstance(user.profile, Profile)

      def test_profile_default_role_is_agent(self):
            user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.assertEqual(user.profile.role, 'agent')

      def test_profile_str(self):
            user = User.objects.create_user(phone_number='09123456789', password='test123')
            user.profile.first_name = 'Ali'
            user.profile.last_name = 'Rezaei'
            user.profile.save()
            self.assertEqual(str(user.profile), '09123456789 - Ali Rezaei')


class OTPModelTest(TestCase):
      def test_generate_code_creates_otp(self):
            otp = OTP.generate_code('09123456789')
            self.assertEqual(otp.phone_number, '09123456789')
            self.assertEqual(len(otp.code), 6)
            self.assertFalse(otp.is_used)

      def test_generate_code_deletes_previous_unused(self):
            otp1 = OTP.generate_code('09123456789')
            otp2 = OTP.generate_code('09123456789')
            self.assertNotEqual(otp1.code, otp2.code)
            self.assertEqual(OTP.objects.filter(phone_number='09123456789', is_used=False).count(), 1)

      def test_otp_str(self):
            otp = OTP.generate_code('09123456789')
            self.assertEqual(str(otp), f"09123456789 - {otp.code}")