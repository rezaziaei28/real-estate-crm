from rest_framework import serializers
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

from accounts.models import Profile, OTP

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

class RequestOTPSerializer(serializers.Serializer):
    phone_number = serializers.CharField(max_length=11)

    def validate_phone_number(self, value):
        if not value.startswith('09') or len(value) != 11:
            raise serializers.ValidationError("Invalid phone number")
        return value

    def create(self, validated_data):
        phone_number = validated_data['phone_number']
        otp = OTP.generate_code(phone_number)
        # Here we just print it for now (later replace with SMS service)
        print(f"OTP for {phone_number}: {otp.code}")
        return otp


class VerifyOTPSerializer(serializers.Serializer):
      phone_number = serializers.CharField(max_length=11)
      code = serializers.CharField(max_length=6)

      def validate(self, data):
            phone_number = data.get('phone_number')
            code = data.get('code')
            
            try:
                  otp = OTP.objects.get(phone_number=phone_number, code=code, is_used=False)
            except OTP.DoesNotExist:
                  raise serializers.ValidationError("Invalid or expired OTP")
            
            # Check expiry (2 minutes)
            from django.utils import timezone
            from datetime import timedelta
            if timezone.now() - otp.created_at > timedelta(minutes=2):
                  otp.delete()
                  raise serializers.ValidationError("OTP expired")
            
            return data

      def create(self, validated_data):
            phone_number = validated_data['phone_number']
            # Mark OTP as used
            OTP.objects.filter(phone_number=phone_number, is_used=False).update(is_used=True)
            
            # Get or create user
            user, created = User.objects.get_or_create(phone_number=phone_number)
            
            return user, created
