from django.dispatch import receiver
from django.db.models.signals import post_save
from botapp.models import BotUser
from users.models import MyUser


@receiver(post_save, sender=BotUser)
def create_myuser_with_phone(sender, instance, created, **kwargs):
    if not created and instance.phone_number:
        MyUser.objects.create_user(
            phone_number=instance.phone_number
        )
        print("Yangi MyUser yaratildi")

