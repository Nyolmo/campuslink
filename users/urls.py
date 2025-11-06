from django.urls import path
from .views import (
    RegisterView,
    ProfileView,
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
)

app_name = "users"

urlpatterns = [
    # Registration
    path("v1/register/", RegisterView.as_view(), name="register"),

    # JWT Authentication
    path("v1/login/", CustomTokenObtainPairView.as_view(), name="login"),
    path("v1/token/refresh/", CustomTokenRefreshView.as_view(), name="token_refresh"),

    # Current user profile
    path("v1/profile/", ProfileView.as_view(), name="profile"),

    # Optional: Password management (future)
    # path("v1/profile/password/", PasswordChangeView.as_view(), name="password_change"),
    # path("v1/password/reset/", PasswordResetView.as_view(), name="password_reset"),
    # path("v1/password/reset/confirm/", PasswordResetConfirmView.as_view(), name="password_reset_confirm"),
]