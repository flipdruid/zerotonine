from django.conf import settings
from django.db import models
from hashid_field import HashidAutoField

from django.utils.translation import gettext_lazy as _
# Create your models here.
class Entry(models.Model):
    id = HashidAutoField(
        primary_key=True, salt=f"abstractentrymodel{settings.HASHID_FIELD_SALT}"
    )
    number = models.CharField(max_length=4, verbose_name=_("Number"))
    straight = models.CharField(max_length=20, verbose_name =_("Straight"))
    ramble = models.CharField(max_length=20, verbose_name =_("Ramble"))
    agent = models.CharField(max_length=50, verbose_name =_("Agent"))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
