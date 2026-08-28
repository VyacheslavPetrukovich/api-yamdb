import re
from rest_framework import serializers
from .models import User, Role


USERNAME_PATTERN = r'^[\w.@+-]+$'


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'bio',
            'email',
            'role'
        ]


class UserCreationSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        # Убрали 'role' — пользователь не выбирает роль при регистрации
        fields = ['email', 'username', 'first_name', 'last_name']
        extra_kwargs = {
            'username': {'required': True},
            'email': {'required': True},
        }

    def validate_username(self, value):
        if value == 'me':
            raise serializers.ValidationError('Username "me" запрещён.')
        if not re.match(USERNAME_PATTERN, value):
            raise serializers.ValidationError(
                f'Username должен соответствовать паттерну {USERNAME_PATTERN}'
            )
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            role=Role.USER,          # Роль по умолчанию
            is_active=False,
        )
        return user


class EmailConfirmationSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    confirmation_code = serializers.CharField(required=True)
