from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import UserViewSet, get_jwt_token, signup

app_name = 'users'

users_router = DefaultRouter()
users_router.register('users', UserViewSet, basename='users')

urlpatterns = [
    path('auth/token/', get_jwt_token, name='token'),
    path('auth/signup/', signup, name='signup'),
    path('', include(users_router.urls)),
]
