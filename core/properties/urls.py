from django.urls import path, include

from .views import IndexView, PropertyListView

app_name = 'properties'

urlpatterns = [
      path('', IndexView.as_view(), name='index'),
      path('list/', PropertyListView.as_view(), name='property_list'),
      
      # API v1
      path('api/v1/', include('properties.api.v1.urls')),

]