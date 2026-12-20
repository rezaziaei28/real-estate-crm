from django.urls import path, include

from .views import (IndexView, PropertyListView, PropertyFormView)

app_name = 'properties'

urlpatterns = [
      path('', IndexView.as_view(), name='index'),
      path('list/', PropertyListView.as_view(), name='property_list'),
      path('add/', PropertyFormView.as_view(), name='property_add'),
      
      # API v1
      path('api/v1/', include('properties.api.v1.urls')),

]