from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core import validators
from django.utils.translation import gettext_lazy as _
from core_apps.users.managers import UserManager
from django.conf import settings
from hashid_field import HashidAutoField


class UsernameValidator(validators.RegexValidator):
    regex = r"^[\w.@+-]+\Z"
    message = _("Your username is not valid. A username can only contain letters, numbers, a dot, "
                "@ symbol, + symbol and a hyphen")

# Create your models here.
class User(AbstractUser):
    id = HashidAutoField(
        primary_key=True, salt=f"abstractusermodel{settings.HASHID_FIELD_SALT}"
    )
    first_name= models.CharField(verbose_name=_("First Name"), max_length=60)
    last_name= models.CharField(verbose_name=_("Last Name"), max_length=60)
    email=models.EmailField(verbose_name=_("Email Address"), unique=True, db_index=True)
    username=models.CharField(verbose_name=_("Username"), max_length=60, unique=True, validators=[UsernameValidator()])
    
    EMAIL_FIELD = "email"
    USERNAME_FIELD="username"
    REQUIRED_FIELDS = ["email", "first_name", "last_name"]
    
    objects = UserManager()
    
    class Meta:
        verbose_name = _("User")
        verbose_name_plural = _("Users")
        ordering = ["-date_joined"] # it is included in AbstractUser class
    
    @property
    def get_full_name(self):
        full_name = f"{self.first_name} {self.last_name}"
        return full_name.strip()