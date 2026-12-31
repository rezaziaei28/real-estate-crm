from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.authentication import JWTAuthentication

from .serializers import (RegisterSerializer, CustomTokenObtainPairSerializer,
                           RequestOTPSerializer, VerifyOTPSerializer)
from accounts.models import OTP, Profile, User

class RegisterAPIView(generics.CreateAPIView):
      serializer_class = RegisterSerializer
      permission_classes = [permissions.AllowAny]
      authentication_classes = [] 

      def create(self, request, *args, **kwargs):
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user = serializer.save()
            return Response({
                  "message": "User registered successfully",
                  "phone_number": user.phone_number
            }, status=201)

class LoginView(TokenObtainPairView):
      serializer_class = CustomTokenObtainPairSerializer
      authentication_classes = [] 
class RequestOTPView(APIView):
      permission_classes = [AllowAny]
      authentication_classes = [] 

      def post(self, request):
            serializer = RequestOTPSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"message": "OTP sent successfully"}, status=200)

class VerifyOTPView(APIView):
      permission_classes = [AllowAny]
      authentication_classes = [] 

      def post(self, request):
            serializer = VerifyOTPSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user, created = serializer.save()

            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)

            # Check if profile is complete
            is_profile_complete = bool(user.profile.first_name and user.profile.last_name)

            # Create response
            response = Response({
                  "message": "Login successful",
                  "is_new_user": created,
                  "is_profile_complete": is_profile_complete,
                  "redirect_to": "/accounts/register/" if not is_profile_complete else "/",
                  "phone_number": user.phone_number
            }, status=200)

            # Set tokens in HttpOnly cookies
            response.set_cookie(
                  key='access_token',
                  value=access_token,
                  httponly=True,
                  # Set to True in production (HTTPS)
                  secure=False, 
                  samesite='Lax'
            )
            response.set_cookie(
                  key='refresh_token',
                  value=str(refresh),
                  httponly=True,
                  secure=False,
                  samesite='Lax'
            )

            return response

class DemoOTPView(APIView):
      permission_classes = [AllowAny]
      authentication_classes = [] 

      def post(self, request):
            phone_number = request.data.get('phone_number')
            if not phone_number:
                  return Response({'error': 'Phone number is required'}, status=400)
            
            try:
                  otp = OTP.objects.filter(phone_number=phone_number, is_used=False).latest('created_at')
                  return Response({'code': otp.code})
            except OTP.DoesNotExist:
                  return Response({'error': 'No OTP found'}, status=404)


class CompleteProfileView(APIView):
      permission_classes = [AllowAny]
      authentication_classes = [] 

      def post(self, request):
            # Try to get user from JWT cookie first
            raw_token = request.COOKIES.get('access_token')
            user = None

            if raw_token:
                  try:
                        from rest_framework_simplejwt.authentication import JWTAuthentication
                        validated = JWTAuthentication().get_validated_token(raw_token)
                        user = JWTAuthentication().get_user(validated)
                  except Exception:
                        pass

            # Fallback to phone_number from body
            if not user:
                  phone_number = request.data.get('phone_number')
                  if not phone_number:
                        return Response({'error': 'Phone number is required'}, status=400)
                  try:
                        user = User.objects.get(phone_number=phone_number)
                  except User.DoesNotExist:
                        return Response({'error': 'User not found'}, status=404)

            profile, created = Profile.objects.get_or_create(user=user)

            profile.first_name = request.data.get('first_name', profile.first_name)
            profile.last_name = request.data.get('last_name', profile.last_name)
            profile.national_id = request.data.get('national_id', profile.national_id)
            profile.license_number = request.data.get('license_number', profile.license_number)
            profile.save()

            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)

            response = Response({'message': 'Profile completed successfully'}, status=200)
            response.set_cookie('access_token', access_token, httponly=True, samesite='Lax')
            response.set_cookie('refresh_token', str(refresh), httponly=True, samesite='Lax')
            return response
class ProfileView(APIView):
      permission_classes = [IsAuthenticated]

      def get(self, request):
            profile = request.user.profile
            return Response({
                  'phone_number': request.user.phone_number,
                  'first_name': profile.first_name,
                  'last_name': profile.last_name,
                  'national_id': profile.national_id,
                  'license_number': profile.license_number,
            })

      def put(self, request):
            profile = request.user.profile
            profile.first_name = request.data.get('first_name', profile.first_name)
            profile.last_name = request.data.get('last_name', profile.last_name)
            profile.national_id = request.data.get('national_id', profile.national_id)
            profile.license_number = request.data.get('license_number', profile.license_number)
            profile.save()
            return Response({'message': 'Profile updated successfully'}) 

class LogoutView(APIView):
      permission_classes = [AllowAny]

      def post(self, request):
            response = Response({'message': 'Logged out successfully'}, status=200)
            response.delete_cookie('access_token')
            response.delete_cookie('refresh_token')
            return response

class DeleteAccountView(APIView):
      permission_classes = [IsAuthenticated]

      def delete(self, request):
            user = request.user
            user.delete()

            response = Response({'message': 'Account deleted successfully'}, status=200)
            response.delete_cookie('access_token')
            response.delete_cookie('refresh_token')
            return response