from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class VisitListView(TemplateView):
      template_name = 'visits/visits.html'