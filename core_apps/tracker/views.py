from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import TemplateView
from django.conf import settings
# Create your views here.
class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "tracker_index.html"
    extra_context = {
        "salt": settings.HASHID_FIELD_SALT,
        "secret": settings.SECRET_KEY,
    }

