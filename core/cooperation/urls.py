from django.urls import path, include
from .views import CooperationListView, CooperationFormView

app_name = 'cooperation'

urlpatterns = [
      path('', CooperationListView.as_view(), name='cooperation_list'),
      path('add/', CooperationFormView.as_view(), name='cooperation_add'),

      # API v1
      path('api/v1/', include('cooperation.api.v1.urls')),
]