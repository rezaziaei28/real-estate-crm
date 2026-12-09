from rest_framework import generics, permissions
from rest_framework.response import Response
from .serializers import RegisterSerializer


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

    