from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.utils import timezone
from datetime import timedelta
from django.test import Client
from rest_framework_simplejwt.tokens import RefreshToken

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

class RequestOTPAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.url = '/accounts/api/v1/otp/request/'

      def test_request_otp_with_valid_phone(self):
            res = self.client.post(self.url, {'phone_number': '09123456789'}, format='json')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertTrue(OTP.objects.filter(phone_number='09123456789').exists())

      def test_request_otp_with_invalid_phone(self):
            res = self.client.post(self.url, {'phone_number': '12345'}, format='json')
            self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

      def test_request_otp_without_phone(self):
            res = self.client.post(self.url, {}, format='json')
            self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)


class VerifyOTPAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.url = '/accounts/api/v1/otp/verify/'
            self.phone = '09123456789'

      def test_verify_otp_creates_user_and_sets_cookies(self):
            otp = OTP.generate_code(self.phone)
            res = self.client.post(self.url, {'phone_number': self.phone, 'code': otp.code}, format='json')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertTrue(User.objects.filter(phone_number=self.phone).exists())
            self.assertIn('access_token', res.cookies)
            self.assertIn('refresh_token', res.cookies)

      def test_verify_otp_marks_code_used(self):
            otp = OTP.generate_code(self.phone)
            self.client.post(self.url, {'phone_number': self.phone, 'code': otp.code}, format='json')
            otp.refresh_from_db()
            self.assertTrue(otp.is_used)

      def test_verify_wrong_code(self):
            OTP.generate_code(self.phone)
            res = self.client.post(self.url, {'phone_number': self.phone, 'code': '000000'}, format='json')
            self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

      def test_verify_expired_otp(self):
            otp = OTP.generate_code(self.phone)
            otp.created_at = timezone.now() - timedelta(minutes=5)
            otp.save()
            res = self.client.post(self.url, {'phone_number': self.phone, 'code': otp.code}, format='json')
            self.assertEqual(res.status_code, status.HTTP_400_BAD_REQUEST)

      def test_verify_returns_redirect_for_new_user(self):
            otp = OTP.generate_code(self.phone)
            res = self.client.post(self.url, {'phone_number': self.phone, 'code': otp.code}, format='json')
            self.assertEqual(res.data['redirect_to'], '/accounts/register/')
            self.assertFalse(res.data['is_profile_complete'])


class CompleteProfileAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.url = '/accounts/api/v1/profile/complete/'
            self.phone = '09123456789'
            self.user = User.objects.create_user(phone_number=self.phone, password='test123')

      def test_complete_profile(self):
            res = self.client.post(self.url, {
                  'phone_number': self.phone,
                  'first_name': 'Ali',
                  'last_name': 'Rezaei',
                  'national_id': '1234567890',
                  'license_number': 'LIC-001',
            }, format='json')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.user.profile.refresh_from_db()
            self.assertEqual(self.user.profile.first_name, 'Ali')
            self.assertEqual(self.user.profile.last_name, 'Rezaei')

      def test_complete_profile_unknown_phone(self):
            res = self.client.post(self.url, {'phone_number': '09000000000', 'first_name': 'X'}, format='json')
            self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)


class ProfileAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.url = '/accounts/api/v1/profile/'
            self.phone = '09123456789'
            self.user = User.objects.create_user(phone_number=self.phone, password='test123')
            self.user.profile.first_name = 'Ali'
            self.user.profile.last_name = 'Rezaei'
            self.user.profile.save()
            self.client.force_authenticate(user=self.user)

      def test_get_profile(self):
            res = self.client.get(self.url)
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(res.data['first_name'], 'Ali')
            self.assertEqual(res.data['phone_number'], self.phone)

      def test_update_profile(self):
            res = self.client.put(self.url, {
                  'first_name': 'Hassan',
                  'last_name': 'Ahmadi',
                  'license_number': 'LIC-999',
            }, format='json')
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.user.profile.refresh_from_db()
            self.assertEqual(self.user.profile.first_name, 'Hassan')

      def test_profile_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.get(self.url)
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

class AccountsHTMLViewTest(TestCase):
      def setUp(self):
            self.client = Client()
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.user.profile.first_name = 'علی'
            self.user.profile.last_name = 'علیانی'
            self.user.profile.save()

      def test_login_page_loads(self):
            res = self.client.get('/accounts/login/')
            self.assertEqual(res.status_code, 200)
            self.assertTemplateUsed(res, 'accounts/login.html')

      def test_verify_page_loads(self):
            res = self.client.get('/accounts/verify/')
            self.assertEqual(res.status_code, 200)
            self.assertTemplateUsed(res, 'accounts/verify.html')

      def test_register_page_loads(self):
            res = self.client.get('/accounts/register/')
            self.assertEqual(res.status_code, 200)
            self.assertTemplateUsed(res, 'accounts/register.html')

      def test_settings_page_loads_for_logged_in_user(self):
            refresh = RefreshToken.for_user(self.user)
            self.client.cookies['access_token'] = str(refresh.access_token)
            res = self.client.get('/accounts/settings/')
            self.assertEqual(res.status_code, 200)
            self.assertTemplateUsed(res, 'accounts/settings.html')

      def test_logout_redirect(self):
            refresh = RefreshToken.for_user(self.user)
            self.client.cookies['access_token'] = str(refresh.access_token)
            res = self.client.get('/accounts/logout/')
            self.assertEqual(res.status_code, 302)
            self.assertEqual(res.url, '/accounts/login/')

class LogoutAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.url = '/accounts/api/v1/logout/'
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')

      def test_logout_clears_cookies(self):
            refresh = RefreshToken.for_user(self.user)
            self.client.cookies['access_token'] = str(refresh.access_token)
            res = self.client.post(self.url)
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertEqual(res.cookies['access_token'].value, '')
            self.assertEqual(res.cookies['refresh_token'].value, '')

      def test_logout_without_auth(self):
            res = self.client.post(self.url)
            self.assertEqual(res.status_code, status.HTTP_200_OK)


class DeleteAccountAPITest(TestCase):
      def setUp(self):
            self.client = APIClient()
            self.url = '/accounts/api/v1/delete-account/'
            self.user = User.objects.create_user(phone_number='09123456789', password='test123')
            self.client.force_authenticate(user=self.user)

      def test_delete_account(self):
            res = self.client.delete(self.url)
            self.assertEqual(res.status_code, status.HTTP_200_OK)
            self.assertFalse(User.objects.filter(phone_number='09123456789').exists())

      def test_delete_account_requires_auth(self):
            self.client.force_authenticate(user=None)
            res = self.client.delete(self.url)
            self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)
