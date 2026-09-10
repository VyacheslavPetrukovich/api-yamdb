from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models


class Role(models.TextChoices):
    USER = 'user', 'Пользователь'
    MODERATOR = 'moderator', 'Модератор'
    ADMIN = 'admin', 'Администратор'


ROLE_LENGTH_BUFFER = 10
ROLE_MAX_LENGTH = max(len(r) for r in Role.values) + ROLE_LENGTH_BUFFER


def validate_username_not_me(value):
    if value.lower() == 'me':
        raise ValidationError(
            'Использовать имя me в качестве username запрещено.'
        )


username_validator = RegexValidator(
    regex=r'^[\w.@+-]+$',
    message='Username может содержать только буквы, цифры и символы @/./+/-/_',
)


class User(AbstractUser):
    username = models.CharField(
        verbose_name='Имя пользователя',
        max_length=150,
        unique=True,
        validators=[username_validator, validate_username_not_me],
    )
    email = models.EmailField(
        verbose_name='Электронная почта',
        unique=True,
    )
    bio = models.TextField(
        verbose_name='Биография',
        blank=True,
    )
    role = models.CharField(
        verbose_name='Роль',
        choices=Role.choices,
        default=Role.USER,
        max_length=ROLE_MAX_LENGTH,
    )
    email_confirmed = models.BooleanField(
        verbose_name='Email подтверждён',
        default=False,
    )

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    @property
    def is_admin(self):
        return self.role == Role.ADMIN or self.is_superuser or self.is_staff

    @property
    def is_moderator(self):
        return self.role == Role.MODERATOR

    class Meta(AbstractUser.Meta):
        ordering = ['username']
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f'{self.username} ({self.email})'
