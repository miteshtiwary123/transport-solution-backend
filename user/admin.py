from django.contrib import admin
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.tokens import RefreshToken

User = get_user_model()

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'mobile', 'name', 'user_type', 'get_access_token', 'get_refresh_token')
    search_fields = ('mobile', 'name')
    readonly_fields = ('get_access_token', 'get_refresh_token')

    def get_access_token(self, obj):
        refresh = RefreshToken.for_user(obj)
        return str(refresh.access_token)
    get_access_token.short_description = 'Access Token'

    def get_refresh_token(self, obj):
        refresh = RefreshToken.for_user(obj)
        return str(refresh)
    get_refresh_token.short_description = 'Refresh Token'
