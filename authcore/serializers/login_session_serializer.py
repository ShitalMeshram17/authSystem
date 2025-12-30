# from rest_framework import serializers
# from django.contrib.auth import authenticate
# from core.models import TblUser
# from django.utils import timezone

# class LoginSerializer(serializers.Serializer):
#     username = serializers.CharField()
#     password = serializers.CharField(write_only=True)

#     def validate(self, data):
#         user = authenticate(username=data['username'], password=data['password'])
#         if not user:
#             raise serializers.ValidationError("Invalid username or password.")
#         if not user.activeuser:
#             raise serializers.ValidationError("User account is inactive.")
#         user.logindate = timezone.now()
#         user.save()
#         data['user'] = user
#         return data


# from rest_framework import serializers
# from django.contrib.auth import authenticate
# from rest_framework.exceptions import AuthenticationFailed
# from bearer.models import TblUser  # Update path based on your actual app name
# from coreconfig.models import TblUser  # Update path based on your actual app name

# class LoginSerializer(serializers.Serializer):
#     username = serializers.CharField()
#     password = serializers.CharField(write_only=True)

#     def validate(self, data):
#         username = data.get("username")
#         password = data.get("password")

#         if username and password:
#             user = authenticate(username=username, password=password)
#             if user:
#                 if not user.activeuser:
#                     raise AuthenticationFailed("User account is deactivated.")
#                 data["user"] = user
#             else:
#                 raise AuthenticationFailed("Invalid credentials.")
#         else:
#             raise serializers.ValidationError("Must include 'username' and 'password'.")

        # return data



from rest_framework import serializers
from custom_auth.models.login_session import LoginSession  # Adjust import

class LoginSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginSession
        fields = "__all__"


# from rest_framework import serializers
# from django.contrib.auth import authenticate
# from custom_auth.models.user import CustomUser  # Adjust your user model import

# class LoginSerializer(serializers.Serializer):
#     username = serializers.CharField()
#     password = serializers.CharField(write_only=True)

#     def validate(self, data):
#         username = data.get("username")
#         password = data.get("password")

#         if not username or not password:
#             raise serializers.ValidationError("Both username and password are required.")

#         user = authenticate(username=username, password=password)

#         if not user:
#             raise serializers.ValidationError("Invalid credentials.")

#         if not user.activeuser:
#             raise serializers.ValidationError("This user is deactivated.")

#         data["user"] = user
#         return data

