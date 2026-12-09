from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from accounts.models import Profile

User = get_user_model()


class RegisterSerializer(serializers.ModelSerializer):
      password = serializers.CharField(write_only=True, required=True)
      first_name = serializers.CharField(required=True)
      last_name = serializers.CharField(required=True)
      national_id = serializers.CharField(required=False, allow_blank=True)
      license_number = serializers.CharField(required=False, allow_blank=True)

      class Meta:
            model = User
            fields = ('phone_number', 'password', 'first_name', 'last_name', 'national_id', 'license_number')

      def create(self, validated_data):
            first_name = validated_data.pop('first_name')
            last_name = validated_data.pop('last_name')
            national_id = validated_data.pop('national_id', '')
            license_number = validated_data.pop('license_number', '')

            user = User.objects.create_user(**validated_data)

            # Update the profile created by signal
            profile = user.profile
            profile.first_name = first_name
            profile.last_name = last_name
            profile.national_id = national_id
            profile.license_number = license_number
            profile.save()

            return user

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
      @classmethod
      def get_token(cls, user):
            token = super().get_token(user)
            
            # Add custom claims
            token['phone_number'] = user.phone_number
            token['first_name'] = user.profile.first_name
            token['role'] = user.profile.role
            
            return token

