from django.db import models
from django.conf import settings


# Create your models here.

class Property(models.Model):
      DEAL_CHOICES = (
            ('sale', 'Sale'),
            ('rent', 'Rent'),
      )
      TYPE_CHOICES = (
            ('apartment', 'Apartment'),
            ('villa', 'Villa'),
            ('commercial', 'Commercial'),
      )

      agent = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='properties')
      title = models.CharField(max_length=200)
      deal_type = models.CharField(max_length=10, choices=DEAL_CHOICES, default='sale')
      property_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='apartment')
      area = models.PositiveIntegerField(help_text="Area in square meters")
      rooms = models.PositiveSmallIntegerField(default=0)
      floor = models.SmallIntegerField(default=0)
      price = models.DecimalField(max_digits=15, decimal_places=0)
      address = models.CharField(max_length=255)
      description = models.TextField(blank=True)
      is_active = models.BooleanField(default=True)
      created_at = models.DateTimeField(auto_now_add=True)
      updated_at = models.DateTimeField(auto_now=True)

      def __str__(self):
            return self.title


class PropertyImage(models.Model):
      property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
      image = models.ImageField(upload_to='properties/')
      is_main = models.BooleanField(default=False)

      def __str__(self):
            return f"Image for {self.property.title}"