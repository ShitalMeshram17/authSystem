from rest_framework import serializers
from accounts.models import TblUser

# class TblUserSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(write_only=True)

#     class Meta:
#         model = TblUser
#         fields = [
#             'user_id',
#             'firstname',
#             'lastname',
#             'email',
#             'username',
#             'password',
#             'role',
#             'created_at',
#             'modified_at',
#             'logindate',
#             'activeuser'
#         ]
#         read_only_fields = ['user_id', 'created_at', 'modified_at', 'logindate', 'activeuser']

#     def create(self, validated_data):
#         password = validated_data.pop('password')
#         user = TblUser(**validated_data)
#         user.set_password(password)
#         user.save()
#         return user
    


import re
from rest_framework import serializers
from django.contrib.auth.hashers import make_password
from custom_auth.models.user import CustomUser  # Adjust import as per your app

class UserRegistrationSerializer(serializers.ModelSerializer):
    confirm_password = serializers.CharField(write_only=True)
    mobile_number = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = [
            'user_id', 'firstname', 'lastname', 'email', 'username', 'mobile_number',
            'password', 'confirm_password', 'role', 'created_at', 'modified_at', 
            'logindate', 'activeuser'
        ]
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def validate_mobile_number(self, value):
        if not re.match(r"^\d{10}$", value):
            raise serializers.ValidationError("Mobile number must be exactly 10 digits.")
        return value

    def validate_password(self, value):
        if len(value) < 8:
            raise serializers.ValidationError(
                {"password": "Password must be at least 8 characters long."}
            )
        if not any(char.isdigit() for char in value):
            raise serializers.ValidationError(
                {"password": "Password must contain at least one digit."}
            )
        if not any(char.isalpha() for char in value):
            raise serializers.ValidationError(
                {"password": "Password must contain at least one letter."}
            )
        return value

    def validate(self, data):
        if data.get("password") != data.get("confirm_password"):
            raise serializers.ValidationError(
                {"confirm_password": "Passwords do not match."}
            )
        return data

    def create(self, validated_data):
        validated_data.pop("confirm_password")
        password = validated_data.pop("password")
        validated_data["password"] = make_password(password)
        return CustomUser.objects.create(**validated_data)














    