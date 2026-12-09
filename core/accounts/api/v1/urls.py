from django.urls import path

from .views import RegisterAPIView

app_name = 'accounts_api_v1'

urlpatterns = [
      path('register/', RegisterAPIView.as_view(), name='register'),
]