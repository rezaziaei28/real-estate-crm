from django.db import models
from django.conf import settings

# Create your models here.

class Customer(models.Model):
      TYPE_CHOICES = (
            ('buyer', 'Buyer'),
            ('seller', 'Seller'),
            ('tenant', 'Tenant'),
      )
      STATUS_CHOICES = (
            ('active', 'Active'),
            ('followup', 'Needs Follow-up'),
            ('pending', 'Pending'),
      )

      agent = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='customers')
      first_name = models.CharField(max_length=50)
      last_name = models.CharField(max_length=50)
      phone_number = models.CharField(max_length=11)
      customer_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='buyer')
      budget = models.CharField(max_length=100, blank=True, help_text="e.g. 8-12 Billion")
      preferred_area = models.CharField(max_length=200, blank=True)
      status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
      last_followup = models.DateField(auto_now=True)
      created_at = models.DateTimeField(auto_now_add=True)

      def __str__(self):
            return f"{self.first_name} {self.last_name}"