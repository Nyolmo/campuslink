from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    model = User

    list_display = (
        "email", "role", "is_verified", "is_staff", "is_active",
        "avatar_preview", "department",
    )
    list_filter = ("role", "is_verified", "is_staff", "is_active")
    search_fields = ("email", "first_name", "last_name", "department")
    ordering = ("email",)
    list_editable = ("is_active", "is_verified", "role")  # optional
    date_hierarchy = "date_joined"  # optional

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal Info", {"fields": (
            "first_name", "last_name", "avatar", "avatar_preview",
            "department", "bio", "user_timezone"
        )}),
        ("Permissions", {"fields": (
            "role", "is_active", "is_staff", "is_superuser",
            "groups", "user_permissions"
        )}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "password1", "password2", "role", "is_staff", "is_active"),
        }),
    )

    readonly_fields = ("date_joined", "last_login", "avatar_preview")

    def avatar_preview(self, obj):
        if obj.avatar:
            return format_html(
                '<img src="{}" style="width:30px;height:30px;border-radius:50%;" />',
                obj.avatar.url,
            )
        return "-"
    avatar_preview.short_description = "Avatar"

    def get_readonly_fields(self, request, obj=None):
        if not request.user.is_superuser:
            return self.readonly_fields + ("role", "is_staff", "is_superuser")
        return self.readonly_fields