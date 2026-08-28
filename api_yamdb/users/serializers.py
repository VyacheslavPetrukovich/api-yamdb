from django.contrib.auth.tokens import default_token_generator
from rest_framework import serializers
from .models import User, Role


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
        extra_kwargs = {
            'role': {'read_only': True},
        }


class UserCreationSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['email', 'username', 'first_name', 'last_name']
        extra_kwargs = {
            'username': {'required': True},
            'email': {'required': True},
        }

    def validate_username(self, value):
        if value == 'me':
            raise serializers.ValidationError('Username "me" запрещён.')
        return value

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError(
                'Такой email уже зарегистрирован.'
            )
        return value

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', ''),
            role=Role.USER,
            is_active=False,
        )
        return user


class EmailConfirmationSerializer(serializers.Serializer):
    username = serializers.CharField(required=True)
    token = serializers.CharField(required=True)

    def validate(self, data):
        username = data['username']
        token = data['token']

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                {'username': 'Пользователь не найден.'}
            )

        if not default_token_generator.check_token(user, token):
            raise serializers.ValidationError(
                {'token': 'Недействительный или истёкший токен.'}
            )

        data['user'] = user
        return data
