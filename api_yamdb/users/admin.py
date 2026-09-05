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
    list_filter = ('role',)

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'password1', 'password2'),
        }),
    )


admin.site.register(User, UserAdmin)
