from django.contrib import admin

from .models import User


class UserAdmin(admin.ModelAdmin):
    list_display = (
        'pk', 'username', 'email',
        'first_name', 'last_name',
        'bio', 'role', 'email_confirmed'
    )
    search_fields = ('username', 'email')
    empty_value_display = '-пусто-'

    @admin.display(description='Email подтверждён')
    def email_confirmed(self, obj):
        return obj.is_email_confirmed


admin.site.register(User, UserAdmin)
