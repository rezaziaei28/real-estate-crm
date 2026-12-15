from django.urls import path, include
from .views import CustomerListView

app_name = 'customers'

urlpatterns = [
      path('', CustomerListView.as_view(), name='customer_list'),
    
      # API v1
      path('api/v1/', include('customers.api.v1.urls')),

]