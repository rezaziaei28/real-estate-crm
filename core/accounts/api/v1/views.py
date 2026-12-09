from rest_framework import generics, permissions
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken

from .serializers import (RegisterSerializer, CustomTokenObtainPairSerializer,
                           RequestOTPSerializer, VerifyOTPSerializer)

class RegisterAPIView(generics.CreateAPIView):
      serializer_class = RegisterSerializer
      permission_classes = [permissions.AllowAny]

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

class RequestOTPView(APIView):
      permission_classes = [AllowAny]

      def post(self, request):
            serializer = RequestOTPSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            serializer.save()
            return Response({"message": "OTP sent successfully"}, status=200)


class VerifyOTPView(APIView):
      permission_classes = [AllowAny]

      def post(self, request):
            serializer = VerifyOTPSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            user, created = serializer.save()

            # Generate JWT tokens
            refresh = RefreshToken.for_user(user)
            
            return Response({
                  "access": str(refresh.access_token),
                  "refresh": str(refresh),
                  "is_new_user": created
            }, status=200)
      