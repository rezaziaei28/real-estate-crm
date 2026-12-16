from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.

class LoginView(TemplateView):
    template_name = 'accounts/login.html'

class SettingsView(TemplateView):
    template_name = 'accounts/settings.html'

class VerifyView(TemplateView):
    template_name = 'accounts/verify.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['phone'] = self.request.GET.get('phone', '')
        return context

class RegisterView(TemplateView):
    template_name = 'accounts/register.html'