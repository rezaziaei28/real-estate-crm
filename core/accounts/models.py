from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db.models.signals import post_save
from django.dispatch import receiver
import random

# Create your models here.


class UserManager(BaseUserManager):
      def create_user(self, phone_number, password=None, **extra_fields):
            if not phone_number:
                  raise ValueError("Phone number is required")
            
            user = self.model(phone_number=phone_number, **extra_fields)
            # We set password even for OTP to avoid issues
            user.set_password(password) 
            user.save(using=self._db)
            return user

      def create_superuser(self, phone_number, password=None, **extra_fields):
            extra_fields.setdefault('is_staff', True)
            extra_fields.setdefault('is_superuser', True)
            return self.create_user(phone_number, password, **extra_fields)


class User(AbstractUser):
      username = None
      phone_number = models.CharField(max_length=11, unique=True)
      
      objects = UserManager()

      USERNAME_FIELD = 'phone_number'
      REQUIRED_FIELDS = []

      def __str__(self):
            return self.phone_number


class Profile(models.Model):
      ROLE_CHOICES = (
            ('manager', 'Manager'),
            ('agent', 'Agent'),
      )
      
      user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
      first_name = models.CharField(max_length=50, blank=True)
      last_name = models.CharField(max_length=50, blank=True)
      national_id = models.CharField(max_length=10, blank=True, null=True)
      license_number = models.CharField(max_length=50, blank=True, null=True)
      role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='agent')
      
      def __str__(self):
            return f"{self.user.phone_number} - {self.first_name} {self.last_name}"


# create profile automatically when a new user is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
      if created:
            Profile.objects.create(user=instance)

class OTP(models.Model):
      phone_number = models.CharField(max_length=11)
      code = models.CharField(max_length=6)
      created_at = models.DateTimeField(auto_now_add=True)
      is_used = models.BooleanField(default=False)

      def __str__(self):
            return f"{self.phone_number} - {self.code}"

      @classmethod
      def generate_code(cls, phone_number):
            code = str(random.randint(100000, 999999))
            cls.objects.filter(phone_number=phone_number, is_used=False).delete()
            return cls.objects.create(phone_number=phone_number, code=code)