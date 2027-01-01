from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count, Sum, Q, F
from django.views.generic import TemplateView, ListView, UpdateView, View, CreateView
from django.conf import settings
from .models import Entry
from .forms import EntryForm
from collections import defaultdict
from django.utils.translation import gettext_lazy as _
# Create your views here.

class HomeTemplateView(TemplateView):
    template_name = "tracker_home.html"

class CreateEntryView(LoginRequiredMixin, CreateView):
    model = Entry
    form_class = EntryForm
    # fields = ["number", "straight", "ramble", "agent", "status"]
    template_name = "tracker_add_entry.html"
    success_url  = reverse_lazy("add_entry")


class DuplicateNumberListView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_duplicates.html"
    context_object_name = "duplicates"

    def get_queryset(self):
        # Find duplicate numbers

        dup_numbers = (
            Entry.objects.filter(status=True)
            .values('number')
            .annotate(count_id=Count('id'))
            .filter(count_id__gt=1)
            .values_list('number', flat=True)
        )
        status_false = Entry.objects.filter(status=True)
        # Return actual duplicate records
        return status_false.filter(number__in=dup_numbers).order_by('number')

class UnorderedDuplicateNumberListView(LoginRequiredMixin, ListView):
    model = Entry
    template_name = "tracker_unordered_duplicates.html"
    context_object_name = "duplicates"

    def get_queryset(self):
        # entries = Entry.objects.filter(status=True)
        entries = Entry.objects.filter(Q(status=True) & Q(ramble__gt=0))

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
        return reverse_lazy("tracker_index")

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

class CompleteDataView(LoginRequiredMixin, ListView):    
    model = Entry
    template_name = "tracker_complete_data.html"
    context_object_name = "entries"

    def get_queryset(self):
        """
        Default queryset: all entries.
        Subclasses can override this to filter differently.
        """
        return Entry.objects.all().order_by("number")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        entries = self.get_queryset()

        # Group entries by first digit
        groups = defaultdict(list)
        for entry in entries:
            first_digit = entry.number[0] if entry.number and entry.number[0].isdigit() else "Other"
            groups[first_digit].append(entry)

        # Sort groups by digit (0-9, then Other)
        sorted_groups = dict(sorted(groups.items(), key=lambda x: (x[0] != "Other", x[0])))

        # Compute totals per group and overall
        context["groups"] = {}
        overall_straight = 0
        overall_ramble = 0

        for key, group_entries in sorted_groups.items():
            entry_ids = [e.id for e in group_entries]
            totals = Entry.objects.filter(id__in=entry_ids).aggregate(
                total_straight=Sum('straight'),
                total_ramble=Sum('ramble')
            )

            total_straight = totals['total_straight'] or 0
            total_ramble = totals['total_ramble'] or 0
            grand_total = total_straight + total_ramble

            overall_straight += total_straight
            overall_ramble += total_ramble

            context["groups"][key] = {
                "entries": group_entries,
                "total_straight": total_straight,
                "total_ramble": total_ramble,
                "grand_total": grand_total,
            }

        # Overall totals
        context["overall_total_straight"] = overall_straight
        context["overall_total_ramble"] = overall_ramble
        context["overall_grand_total"] = overall_straight + overall_ramble

        return context

class RemovedEntriesView(CompleteDataView):
    def get_queryset(self):
        return Entry.objects.filter(status=False).order_by("number")

class RemovedEntriesSummaryView(RemovedEntriesView):
    template_name = "tracker_complete_data.html"


class ActiveOnlyEntriesListView(CompleteDataView):
    def get_queryset(self):
        return Entry.objects.filter(status=True).order_by("number")

class NoDuplicateNumberListView(CompleteDataView):
    """Active entries whose number appears only once (exact match)."""

    def get_queryset(self):
        active = Entry.objects.filter(status=True)
        unique_numbers = (
            active.values("number")
            .annotate(count_id=Count("id"))
            .filter(count_id=1)
            .values_list("number", flat=True)
        )
        return active.filter(number__in=unique_numbers).order_by("number")

class NoDuplicateUpdateView(LoginRequiredMixin, UpdateView):
    """Edit an entry from the No Duplicates page, then return to it."""

    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("tracker_no_duplicate")

class CompleteDataUpdateView(LoginRequiredMixin, UpdateView):
    model = Entry
    fields = ["number", "straight", "ramble", "agent", "status"]  # choose the fields you want editable
    template_name = "tracker_unordered_update.html"

    def get_success_url(self):
        return reverse_lazy("tracker_entries_complete_data")

class RemoveDuplicateUpdateView(LoginRequiredMixin, View):
    def post(self, request, pk):
        entry = get_object_or_404(Entry, pk=pk)
        entry.status = not entry.status
        entry.save()
        return redirect("tracker_duplicate")

class RemoveUnoderedDuplicateUpdateView(LoginRequiredMixin, View):
    def post(self, request, pk):
        entry = get_object_or_404(Entry, pk=pk)
        entry.status = not entry.status
        entry.save()
        return redirect("tracker_unordered_duplicate")

class EnableRemovedEntryUpdateView(LoginRequiredMixin, View):
    def post(self, request, pk):
        entry = get_object_or_404(Entry, pk=pk)
        entry.status = True
        entry.save()
        return redirect("removed_entries")

class AgentGroupedEntriesDetailsView(LoginRequiredMixin, TemplateView):
    template_name = "tracker_agent_grouped_entries_detail.html"

    def get_queryset(self):
        """
        Default queryset: all entries.
        Subclasses can override this to filter differently.
        """
        return Entry.objects.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        qs = self.get_queryset().order_by("agent", "-created_at")
        agents = {}
        # qs = Entry.objects.all().order_by("agent", "-created_at")

        for entry in qs:
            if entry.agent not in agents:
                agents[entry.agent] = {
                    "entries": [],
                    "straight_total": 0,
                    "ramble_total": 0,
                    "grand_total": 0,
                }

            agents[entry.agent]["entries"].append(entry)
            agents[entry.agent]["straight_total"] += entry.straight
            agents[entry.agent]["ramble_total"] += entry.ramble
            agents[entry.agent]["grand_total"] += entry.straight + entry.ramble

        context["groups"] = agents

        context["overall"] = qs.aggregate(
            overall_straight=Sum("straight"),
            overall_ramble=Sum("ramble"),
            overall_grand=Sum(F("straight") + F("ramble")),
        )

        return context

class AgentGroupedEntriesAbove10(AgentGroupedEntriesDetailsView):
    
    def get_queryset(self):
        statusTrue = Entry.objects.filter(status=True)
        above10 = statusTrue.filter(Q(straight__gt=10) | Q(ramble__gt=10))
        return above10


class AgentGroupedStraightAbove5(AgentGroupedEntriesDetailsView):
    """Active entries with Straight greater than 5, grouped by agent."""

    def get_queryset(self):
        return Entry.objects.filter(status=True, straight__gt=5)


class AgentGroupedStraightAbove10(AgentGroupedEntriesDetailsView):
    """Active entries with Straight greater than 10, grouped by agent."""

    def get_queryset(self):
        return Entry.objects.filter(status=True, straight__gt=10)


class AgentGroupedRambleAbove10(AgentGroupedEntriesDetailsView):
    """Active entries with Ramble greater than 10, grouped by agent."""

    def get_queryset(self):
        return Entry.objects.filter(status=True, ramble__gt=10)


class AgentGroupedEntriesSummaryView(AgentGroupedEntriesDetailsView):
    template_name = "tracker_agent_grouped_entries_detail.html"    


class AgentGroupedRemoveEntriesDetailsView(AgentGroupedEntriesDetailsView):
    def get_queryset(self):
        return Entry.objects.filter(status=False)

class AgentGroupedRemoveEntriesSummaryView(AgentGroupedRemoveEntriesDetailsView):
    template_name = "tracker_agent_grouped_entries_detail.html"


class Error400(TemplateView):
    template_name = "error_400.html"

class Error403(TemplateView):
    template_name = "error_403.html"

class Error404(TemplateView):
    template_name = "error_404.html"


class Error500(TemplateView):
    template_name = "error_500.html"