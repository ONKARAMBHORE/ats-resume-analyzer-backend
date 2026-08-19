from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import User
from .serializers import RegisterSerializer, ProfileSerializer
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status
from .serializers import ChangePasswordSerializer

from django.core.mail import send_mail
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes

from .serializers import ForgotPasswordSerializer

from django.utils.http import urlsafe_base64_decode



# REGISTER API

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


# PROFILE API

class ProfileView(generics.RetrieveAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user


# lOGOUT API
class LogoutView(APIView):      # Logout API
    permission_classes = [IsAuthenticated]          # Only logged-in users can access this API
    def post(self, request):                        # Handle POST request for logout
        refresh = request.data.get(refresh)         # Get refresh token from request body
        token = RefreshToken(refresh)               # Convert refresh token into a JWT token object
        token.blacklist()                           # Invalidate the refresh token so it cannot be used again

        return Response(
            {"message":"Logout successful"},
            status=status.HTTP_205_RESET_CONTENT,   # Return success response with HTTP 205 status
        )



# Change Password API
class ChangePasswordView(APIView):     # Change Password API
    permission_classes = [IsAuthenticated]
    def post(self,request):
        serializer = ChangePasswordSerializer(data=request.data)  # Validate the input data
        serializer.is_valid(raise_exception=True)        # Raise an error if data is invalid
        user = request.user                         # Get the currently logged-in user

        if not user.check_password(serializer.validated_data["old_password"]):      # Check if the old password is correct
            return Response(
                {"error": "Old password is incorrect"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        user.set_password(serializer.validated_data["new_password"])  # Set the new password (automatically hashes it)
        user.save()     # save the password

        return Response(
            {"message": "Password changed successfully"},
            status=status.HTTP_200_OK,                      # Return success response
        )


# forgot password api

class ForgotPasswordView(APIView):
    permission_classes = []
    def post(self, request):
        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        email = serializer.validated_data["email"]
        user = User.objects.filter(email=email).first()

        if user:
            uid = urlsafe_base64_encode(force_bytes(user.pk))

            token = default_token_generator.make_token(user)

            reset_link = f"http://127.0.0.1:8000/api/accounts/reset-password/{uid}/{token}/"

            send_mail("Password Reset", reset_link, None, [email],)

        return Response({"message":"if the email exists, a reset link has been sent."})


    # Reset API View

class ResetPasswordView(APIView):
    permission_classes = []
    def post(self, request, uidb64, token):
        password = request.data.get("password")
        try:
            uid = urlsafe_base64_decode(uidb64).decode()
            user = User.objects.get(pk=uid)
        except Exception:
            return Response(
                {"error": "Invalid link"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        if not default_token_generator.check_token(user, token):
            return Response(
                {"error": "Invalid token"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        user.set_password(password)
        user.save()
        return Response(
            {"message": "Password reset successful"}
        )