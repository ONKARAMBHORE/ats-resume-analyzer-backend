from django.urls import path

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import RegisterView, ProfileView, LogoutView, ChangePasswordView, ForgotPasswordView, ResetPasswordView

urlpatterns = [

    path("register/", RegisterView.as_view()),

    path("login/", TokenObtainPairView.as_view()),

    path("refresh/", TokenRefreshView.as_view()),

    path("profile/", ProfileView.as_view()),

    path("logout/", LogoutView.as_view()),

    path("change-password/", ChangePasswordView.as_view()),

    path("forgot-password/", ForgotPasswordView.as_view()),

    path("reset-password/<uidb64>/<token>/", ResetPasswordView.as_view(),),

]