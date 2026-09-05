from api.permissions import IsAdmin
from django.conf import settings
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.filters import SearchFilter
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken

from .models import User
from .serializers import (EmailConfirmationSerializer, UserCreationSerializer,
                          UserSerializer)


class UserViewSet(viewsets.ModelViewSet):
    serializer_class = UserSerializer
    queryset = User.objects.all()
    permission_classes = [IsAdmin]
    lookup_field = 'username'
    filter_backends = [SearchFilter]
    search_fields = ['username']
    http_method_names = ['get', 'post', 'patch', 'delete']

    @action(
        methods=['patch', 'get'],
        detail=False,
        permission_classes=[permissions.IsAuthenticated]
    )
    def me(self, request):
        if request.method == 'GET':
            serializer = UserSerializer(request.user)
            return Response(serializer.data)

        data = request.data.copy()
        data.pop('role', None)

        serializer = UserSerializer(
            request.user,
            data=data,
            partial=True
        )
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)


def _send_confirmation_code(user):
    """Генерирует токен и отправляет письмо с кодом подтверждения."""
    confirmation_code = default_token_generator.make_token(user)
    send_mail(
        'Confirmation code',
        f'Your code: {confirmation_code}',
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently=False,
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    username = request.data.get('username')
    email = request.data.get('email')
    if username:
        user_by_username = User.objects.filter(username=username).first()
        if user_by_username:
            if user_by_username.email == email:
                # Повторный signup: генерируем новый код и отправляем письмо
                _send_confirmation_code(user_by_username)
                return Response(
                    {
                        'email': user_by_username.email,
                        'username': user_by_username.username
                    },
                    status=status.HTTP_200_OK
                )
            else:
                return Response(
                    {'username': ['Такой username уже используется.']},
                    status=status.HTTP_400_BAD_REQUEST
                )

    serializer = UserCreationSerializer(data=request.data)
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    validated_data = serializer.validated_data

    existing_user_by_email = (
        User.objects.filter(email=validated_data['email']).first()
    )
    if existing_user_by_email:
        return Response(
            {'email': ['Этот email уже используется.']},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = serializer.save()

    _send_confirmation_code(user)

    return Response(
        {'email': user.email, 'username': user.username},
        status=status.HTTP_200_OK
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def get_jwt_token(request):
    serializer = EmailConfirmationSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    username = serializer.validated_data['username']
    code = serializer.validated_data['confirmation_code']

    user = get_object_or_404(User, username=username)

    if not default_token_generator.check_token(user, code):
        return Response(
            {'confirmation_code': [
                'Недействительный или истёкший код подтверждения.'
            ]},
            status=status.HTTP_400_BAD_REQUEST
        )

    if not user.email_confirmed:
        user.email_confirmed = True
        user.is_active = True
        user.save(update_fields=['email_confirmed', 'is_active'])

    jwt_token = AccessToken.for_user(user)
    return Response({'token': str(jwt_token)})
