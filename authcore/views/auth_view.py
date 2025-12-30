from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from accounts.models import TblUser
from accounts.serializers import TblUserSerialize
from utils.custom_pagination import CustomPagination 
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from custom_auth.serializers.user_serializer import TblUserSerializer
from custom_auth.models.login_session import LoginSession
from django.utils import timezone

from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.token_blacklist.models import BlacklistedToken, OutstandingToken



class UserListCreateView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        users = TblUser.objects.filter(activeuser=True).order_by("user_id")
        paginator = CustomPagination()
        page = paginator.paginate_queryset(users, request)
        serializer = TblUserSerializer(page, many=True)
        return paginator.get_custom_paginated_response(
            data=serializer.data,
            extra_fields={"success": True, "message": "Users retrieved successfully."},
        )

    def post(self, request):
        serializer = TblUserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(
                {"message": "User registered successfully."},
                status=status.HTTP_201_CREATED,
            )
        return Response(
            {"message": "Registration failed.", "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST,
        )




class UserLoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"message": "Username and password are required."},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(request, username=username, password=password)

        if user is not None:
            # Create JWT tokens
            refresh = RefreshToken.for_user(user)

            # Save login session
            LoginSession.objects.create(
                user=user,
                login_time=timezone.now(),
                user_agent=request.META.get("HTTP_USER_AGENT", ""),
                ip_address=request.META.get("REMOTE_ADDR")
            )

            # Update login date
            user.logindate = timezone.now()
            user.save()

            return Response({
                "message": "Login successful.",
                "refresh": str(refresh),
                "access": str(refresh.access_token),
                "user": TblUserSerializer(user).data
            }, status=status.HTTP_200_OK)

        return Response(
            {"message": "Invalid username or password."},
            status=status.HTTP_401_UNAUTHORIZED
        )
    



class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            # Get all tokens of the user and blacklist them
            tokens = OutstandingToken.objects.filter(user=request.user)
            for token in tokens:
                _, _ = BlacklistedToken.objects.get_or_create(token=token)

            return Response({"message": "Logout successful. Tokens blacklisted."}, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": "Logout failed.", "details": str(e)}, status=status.HTTP_400_BAD_REQUEST)
