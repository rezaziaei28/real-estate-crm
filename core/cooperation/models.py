from django.db import models
from django.conf import settings

from properties.models import Property
# Create your models here.

class CooperationRequest(models.Model):
      STATUS_CHOICES = (
            ('pending', 'Pending'),
            ('accepted', 'Accepted'),
            ('rejected', 'Rejected'),
      )

      property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='cooperation_requests')
      requester = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='sent_cooperations')
      owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='received_cooperations', null=True, blank=True)
      status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
      message = models.TextField(blank=True)
      contact_phone = models.CharField(max_length=11, blank=True)
      created_at = models.DateTimeField(auto_now_add=True)

      def __str__(self):
            return f"Cooperation for {self.property.title} - {self.status}"