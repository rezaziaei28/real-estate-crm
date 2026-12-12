from django.urls import path, include

from .views import LoginView

app_name = 'accounts'

urlpatterns = [
      # HTML views
      path('login/', LoginView.as_view(), name='login_page'),

      # API v1
      path('api/v1/', include('accounts.api.v1.urls')),

]