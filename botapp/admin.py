from django.contrib import admin
from botapp.models import BotUser

class BotUserAdmin(admin.ModelAdmin):
    list_display = ["id", "user_id", "full_name", "username", "is_active", "created_at", "updated_at"]
    readonly_fields = ["user_id", "created_at", "updated_at"]

admin.site.register(BotUser, BotUserAdmin)