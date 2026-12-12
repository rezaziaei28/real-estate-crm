from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class CooperationListView(TemplateView):
    template_name = 'cooperation/cooperation.html'