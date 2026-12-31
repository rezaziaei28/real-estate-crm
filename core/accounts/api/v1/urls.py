from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (RegisterAPIView, RegisterAPIView, LoginView,
                     RequestOTPView, VerifyOTPView, DemoOTPView,
                     CompleteProfileView, ProfileView,
                     LogoutView, DeleteAccountView)

app_name = 'accounts_api_v1'

urlpatterns = [
      path('register/', RegisterAPIView.as_view(), name='register'),

      # login 
      path('login/', LoginView.as_view(), name='login'),
      path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
      path('otp/demo/', DemoOTPView.as_view(), name='otp_demo'),
      path('profile/complete/', CompleteProfileView.as_view(), name='complete_profile'),

      path('otp/request/', RequestOTPView.as_view(), name='otp_request'),
      path('otp/verify/', VerifyOTPView.as_view(), name='otp_verify'),

      path('logout/', LogoutView.as_view(), name='logout'),
      path('delete-account/', DeleteAccountView.as_view(), name='delete_account'),
      
      # profile user 
      path('profile/', ProfileView.as_view(), name='profile'),
]