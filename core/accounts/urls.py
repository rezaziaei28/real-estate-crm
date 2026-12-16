from django.urls import path, include

from .views import (LoginView, SettingsView, VerifyView,
                    RegisterView,)

app_name = 'accounts'

urlpatterns = [
      # HTML views
      path('login/', LoginView.as_view(), name='login_page'),
      path('verify/', VerifyView.as_view(), name='verify'),
      path('register/', RegisterView.as_view(), name='register'),

      path('settings/', SettingsView.as_view(), name='settings'),
      # API v1
      path('api/v1/', include('accounts.api.v1.urls')),

]