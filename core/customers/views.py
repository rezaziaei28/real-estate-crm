from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class CustomerListView(TemplateView):
    template_name = 'customers/customers.html'