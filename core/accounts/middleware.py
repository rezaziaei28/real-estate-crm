from django.contrib.auth import get_user_model
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.exceptions import InvalidToken, TokenError

User = get_user_model()

class JWTAuthenticationMiddleware:
      def __init__(self, get_response):
            self.get_response = get_response

      def __call__(self, request):
            # Try to get token from cookie
            raw_token = request.COOKIES.get('access_token')
            
            if raw_token:
                  try:
                        validated_token = JWTAuthentication().get_validated_token(raw_token)
                        user = JWTAuthentication().get_user(validated_token)
                        request.user = user
                  except (InvalidToken, TokenError):
                        pass
            
            return self.get_response(request)