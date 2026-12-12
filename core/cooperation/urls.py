from django.urls import path
from .views import CooperationListView

app_name = 'cooperation'

urlpatterns = [
      path('', CooperationListView.as_view(), name='cooperation_list'),
]