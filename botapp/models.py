from django.db import models


class BotUser(models.Model):
    user_id = models.CharField(max_length=100)
    full_name = models.CharField(max_length=512, null=True, blank=True)
    username = models.CharField(max_length=255, null=True, blank=True)
    phone_number = models.CharField(max_length=15, null=True, blank=True)

    is_active = models.CharField()
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name or "Unknown"



