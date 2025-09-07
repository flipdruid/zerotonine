from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from .models import Entry

@admin.register(Entry)
class EntryAdmin(ImportExportModelAdmin):
    list_display =[
        "id",
        "number",
        "straight",
        "ramble",
        "status",
        "agent",
        "created_at",
        "updated_at",
    ]