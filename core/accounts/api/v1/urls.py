from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import RegisterAPIView, RegisterAPIView, LoginView

app_name = 'accounts_api_v1'

urlpatterns = [
      path('register/', RegisterAPIView.as_view(), name='register'),

      # login 
      path('login/', LoginView.as_view(), name='login'),
      path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]