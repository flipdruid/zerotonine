from django.contrib import admin
from .models import Entry

@admin.register(Entry)
class EntryAdmin(admin.ModelAdmin):
    list_display =[
        "id",
        "number",
        "straight",
        "ramble",
        "agent",
        "created_at",
        "updated_at",
    ]