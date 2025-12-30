from django.urls import path
from bearer.views.auth_views import LoginView
from custom_auth.views.auth_views import LogoutAPIView
from custom_auth.views.auth_views import UserListCreateView

urlpatterns = [
    path("register/", UserListCreateView.as_view(), name="user-register"),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
]
