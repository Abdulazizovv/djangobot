from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.core.exceptions import ValidationError

def phone_number_validator(value: str):
    if not value:
        raise ValidationError("Phone number is not set")
    
    if not value.startswith("+998"):
        raise ValidationError("Phone number must start with +998")
    
    if not value.replace("+", "").isdigit():
        raise ValidationError("Phone number must include only number")
    
    if len(value) != 13:
        raise ValidationError("Phone number format must be: +998901234567")


class MyUserManager(BaseUserManager):

    def create_user(self, phone_number: str, password=None, **kwargs):
        if not phone_number:
            raise ValidationError("Phone number is required")
        user = self.model(phone_number=phone_number, **kwargs)
        user.set_password(password)
        user.save()
        return user
    
    def create_superuser(self, phone_number, password=None, **kwargs):
        user = self.create_user(phone_number, password)
        user.is_staff = True
        user.is_superuser = True
        user.save()
        return user
    



class MyUser(AbstractUser):
    username = None
    phone_number = models.CharField(max_length=15, validators=[phone_number_validator], unique=True)
    email = None

    USERNAME_FIELD = "phone_number"

    objects = MyUserManager()

    def __str__(self):
        return self.phone_number