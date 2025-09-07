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
    straight = models.CharField(max_length=20, verbose_name =_("Straight"), default="0")
    ramble = models.CharField(max_length=20, verbose_name =_("Ramble"), default="0")
    agent = models.CharField(max_length=50, verbose_name =_("Agent"), default="Agent")
    status = models.BooleanField(verbose_name =_("Status"), default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def normalized_number(self):
        """Return digits in sorted order so 521 → 125"""
        return "".join(sorted(self.number))

    class Meta:
        ordering = ["-created_at"]
