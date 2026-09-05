from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

from .models import User


class UserAdmin(BaseUserAdmin):
    list_display = (
        'pk', 'username', 'email',
        'first_name', 'last_name',
        'bio', 'role', 'email_confirmed'
    )
    search_fields = ('username', 'email')
    empty_value_display = '-пусто-'

    @admin.display(description='Email подтверждён')
    def email_confirmed(self, obj):
        return obj.email_confirmed

    list_filter = ('role',)


admin.site.register(User, UserAdmin)
