from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "role",
            "avatar",
            "department",
            "bio",
            "user_timezone",
            "is_verified",
        ]
        read_only_fields = ["id", "is_verified"]

    def update(self, instance, validated_data):
        # Allow profile updates
        for attr, value in validated_data.items():
            if attr == "password":
                instance.set_password(value)
            else:
                setattr(instance, attr, value)
        instance.save()
        return instance


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])

    class Meta:
        model = User
        fields = [
            "email",
            "first_name",
            "last_name",
            "password",
            "role",
            "avatar",
            "department",
            "bio",
            "user_timezone",
        ]

    def validate_email(self, value):
        value = value.lower()
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def validate_role(self, value):
        request = self.context.get("request")
        if value in ["professor", "admin"]:
            if not request or not request.user.is_staff:
                raise serializers.ValidationError("Only admins can assign this role.")
        return value

    def create(self, validated_data):
        return User.objects.create_user(
            email=validated_data["email"],
            password=validated_data["password"],
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", ""),
            role=validated_data.get("role", "student"),
            avatar=validated_data.get("avatar", None),
            department=validated_data.get("department", ""),
            bio=validated_data.get("bio", ""),
            timezone=validated_data.get("user_timezone", "Africa/Nairobi"),
        )
