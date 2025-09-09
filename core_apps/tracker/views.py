from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import render
from django.db.models import Count
from django.views.generic import TemplateView, ListView, UpdateView
from django.conf import settings
from .models import Entry
from collections import defaultdict
# Create your views here.
class RemovedEntriesView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_removed_entries.html"
    context_object_name = "entries"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        entries = Entry.objects.all().order_by("number")
        entries = Entry.objects.filter(status=False).order_by("number")

        groups = defaultdict(list)
        for entry in entries:
            if entry.number and entry.number[0].isdigit():
                first_digit = entry.number[0]
                groups[first_digit].append(entry)
            else:
                groups["Other"].append(entry)

        # sort groups by digit (0-9, then Other)
        sorted_groups = dict(sorted(groups.items(), key=lambda x: (x[0] != "Other", x[0])))

        context["groups"] = sorted_groups
        return context

class DuplicateNumberListView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_duplicates.html"
    context_object_name = "duplicates"

    def get_queryset(self):
        # Find duplicate numbers
        dup_numbers = (
            Entry.objects
            .values('number')
            .annotate(count_id=Count('id'))
            .filter(count_id__gt=1)
            .values_list('number', flat=True).filter(status=True)
        )

        # Return actual duplicate records
        return Entry.objects.filter(number__in=dup_numbers).order_by('number')

class UnorderedDuplicateNumberListView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_unordered_duplicates.html"
    context_object_name = "duplicates"

    # def get_queryset(self):
    #     # Group entries by normalized_number
    #     entries = Entry.objects.all()

    #     # Build a dictionary: {normalized_number: [entries]}
    #     groups = {}
    #     for entry in entries:
    #         key = entry.normalized_number()
    #         groups.setdefault(key, []).append(entry)

    #     # Keep only groups that have duplicates
    #     duplicates = [group for group in groups.values() if len(group) > 1]

    #     return duplicates

    def get_queryset(self):
        entries = Entry.objects.filter(status=True)

        # Group entries by normalized_number
        groups = {}
        for entry in entries:
            key = entry.normalized_number()
            groups.setdefault(key, []).append(entry)

        # Keep only groups that have duplicates
        duplicates = [group for group in groups.values() if len(group) > 1]

        # Sort groups by their normalized key (lowest → highest)
        duplicates.sort(key=lambda g: g[0].normalized_number())

        return duplicates

class UnorderedDuplicateNumberListViewCRUD(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_unordered_duplicates_crud.html"
    context_object_name = "duplicates"

    def get_queryset(self):
        entries = Entry.objects.filter(status=True)

        # Group entries by normalized_number
        groups = {}
        for entry in entries:
            key = entry.normalized_number()
            groups.setdefault(key, []).append(entry)

        # Keep only groups that have duplicates
        duplicates = [group for group in groups.values() if len(group) > 1]

        # Sort groups by their normalized key (lowest → highest)
        duplicates.sort(key=lambda g: g[0].normalized_number())

        return duplicates

class UnorderedDuplicateUpdate(LoginRequiredMixin, UpdateView):
    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]  # choose the fields you want editable
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("tracker_unordered_duplicate_crud")

class DuplicateUpdateFromIndex(LoginRequiredMixin, UpdateView):
    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]  # choose the fields you want editable
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("tracker_home")

class DuplicateUpdateFromDuplicates(LoginRequiredMixin, UpdateView):
    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]  # choose the fields you want editable
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("tracker_duplicate")

class UnorderedDuplicateUpdateFromUnorderedDuplicates(LoginRequiredMixin, UpdateView):
    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]  # choose the fields you want editable
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("tracker_unordered_duplicate")

class RemoveDuplicateEntriesUpdateView(LoginRequiredMixin, UpdateView):
    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]  # choose the fields you want editable
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("removed_entries")


class GroupedNumberView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_index.html"
    context_object_name = "entries"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        entries = Entry.objects.all().order_by("number")

        groups = defaultdict(list)
        for entry in entries:
            if entry.number and entry.number[0].isdigit():
                first_digit = entry.number[0]
                groups[first_digit].append(entry)
            else:
                groups["Other"].append(entry)

        # sort groups by digit (0-9, then Other)
        sorted_groups = dict(sorted(groups.items(), key=lambda x: (x[0] != "Other", x[0])))

        context["groups"] = sorted_groups
        return context

class CompleteDataView(GroupedNumberView):
    template_name = "tracker_complete_data.html"



class Error400(TemplateView):
    template_name = "error_400.html"


class Error403(TemplateView):
    template_name = "error_403.html"


class Error404(TemplateView):
    template_name = "error_404.html"


class Error500(TemplateView):
    template_name = "error_500.html"