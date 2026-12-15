from django.urls import path, include
from .views import CooperationListView

app_name = 'cooperation'

urlpatterns = [
      path('', CooperationListView.as_view(), name='cooperation_list'),

      # API v1
      path('api/v1/', include('cooperation.api.v1.urls')),
]