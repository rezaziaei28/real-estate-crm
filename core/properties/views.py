from django.shortcuts import render
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

class IndexView(LoginRequiredMixin, TemplateView):
    template_name = 'properties/index.html'
    login_url = 'accounts:login_page' # Redirects to login page if not authenticated


class PropertyListView(LoginRequiredMixin, TemplateView):
    template_name = 'properties/properties.html'
    login_url = 'accounts:login_page'

class PropertyFormView(LoginRequiredMixin, TemplateView):
    template_name = 'properties/property_form.html'
    login_url = 'accounts:login_page'

class PropertyDetailView(LoginRequiredMixin, TemplateView):
    template_name = 'properties/property_detail.html'
    login_url = 'accounts:login_page'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['property_id'] = self.kwargs['pk']
        return context