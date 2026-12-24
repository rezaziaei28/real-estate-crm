from django.urls import path, include
from .views import CustomerListView, CustomerFormView

app_name = 'customers'

urlpatterns = [
      path('', CustomerListView.as_view(), name='customer_list'),
      path('add/', CustomerFormView.as_view(), name='customer_add'),

      # API v1
      path('api/v1/', include('customers.api.v1.urls')),

]