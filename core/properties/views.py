from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class IndexView(TemplateView):
    template_name = 'properties/index.html'

class PropertyListView(TemplateView):
    template_name = 'properties/properties.html'