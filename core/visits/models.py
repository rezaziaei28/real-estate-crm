from django.db import models
from django.conf import settings

from customers.models import Customer
from properties.models import Property
# Create your models here.

class Visit(models.Model):
      STATUS_CHOICES = (
            ('scheduled', 'Scheduled'),
            ('confirmed', 'Confirmed'),
            ('canceled', 'Canceled'),
            ('done', 'Done'),
      )

      agent = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='visits')
      customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='visits')
      property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='visits')
      visit_date = models.DateField()
      visit_time = models.TimeField()
      status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='scheduled')
      notes = models.TextField(blank=True)
      created_at = models.DateTimeField(auto_now_add=True)

      def __str__(self):
            return f"Visit for {self.property.title} by {self.customer.last_name}"

