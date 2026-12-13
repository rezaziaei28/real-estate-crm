from django.urls import path

from .views import IndexView, PropertyListView

app_name = 'properties'

urlpatterns = [
      path('', IndexView.as_view(), name='index'),
      path('list/', PropertyListView.as_view(), name='property_list'),
]