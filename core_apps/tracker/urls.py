from django.contrib import admin
from django.urls import path, include
from core_apps.tracker import views

urlpatterns = [
    path("", views.HomeTemplateView.as_view(), name="tracker_home"),
    path("tracker-index", views.GroupedNumberView.as_view(), name="tracker_index"),
    path("entries-complete-data/", views.CompleteDataView.as_view(), name="tracker_entries_complete_data"),
    path("add-entry/", views.CreateEntryView.as_view(), name="add_entry"),
    path("removed-entries/", views.RemovedEntriesView.as_view(), name="removed_entries"),
    path("removed-entries-summary/", views.RemovedEntriesSummaryView.as_view(), name="removed_entries_summary"),
    path("agent-group-remove-entries/", views.AgentGroupedRemoveEntriesDetailsView.as_view(), name="tracker_agent_grouped_remove_entries"),
    path("agent-group-remove-summary/", views.AgentGroupedRemoveEntriesSummaryView.as_view(), name="tracker_agent_grouped_remove_entries_summary"),
    path("agent-group-entries/", views.AgentGroupedEntriesDetailsView.as_view(), name="tracker_agent_grouped_entries"),
    path("agent-group-above10/", views.AgentGroupedEntriesAbove10.as_view(), name="tracker_agent_grouped_above10"),
    path("agent-group-straight-above5/", views.AgentGroupedStraightAbove5.as_view(), name="tracker_agent_grouped_straight_above5"),
    path("agent-group-straight-above10/", views.AgentGroupedStraightAbove10.as_view(), name="tracker_agent_grouped_straight_above10"),
    path("agent-group-ramble-above10/", views.AgentGroupedRambleAbove10.as_view(), name="tracker_agent_grouped_ramble_above10"),
    path("agent-group-summary/", views.AgentGroupedEntriesSummaryView.as_view(), name="tracker_agent_grouped_entries_summary"),
    path("enable-removed-entries/<str:pk>/enable/", views.EnableRemovedEntryUpdateView.as_view(), name="enable_removed_entries"),
    path("active-only-entries/", views.ActiveOnlyEntriesListView.as_view(), name="active_only_entries"),
    path("duplicates/", views.DuplicateNumberListView.as_view(), name="tracker_duplicate"),
    path("no-duplicates/", views.NoDuplicateNumberListView.as_view(), name="tracker_no_duplicate"),
    path("remove-duplicate/<str:pk>/delete/", views.RemoveDuplicateUpdateView.as_view(), name="tracker_remove_duplicate"),
    path("remove-unordered-duplicate/<str:pk>/delete/", views.RemoveUnoderedDuplicateUpdateView.as_view(), name="tracker_remove_unordered_duplicate"),
    path("unordered-duplicates/", views.UnorderedDuplicateNumberListView.as_view(), name="tracker_unordered_duplicate"),
    path("unordered-duplicates-crud/", views.UnorderedDuplicateNumberListViewCRUD.as_view(), name="tracker_unordered_duplicate_crud"),
    path("unordered-duplicates-crudv1/<str:pk>/update/", views.UnorderedDuplicateUpdate.as_view(), name="tracker_unordered_update"),
    path("duplicates-crud-from-index/<str:pk>/update/", views.DuplicateUpdateFromIndex.as_view(), name="tracker_duplicate_update_from_index"),
    path("duplicates-crud-from-duplicates/<str:pk>/update/", views.DuplicateUpdateFromDuplicates.as_view(), name="tracker_update_from_duplicates"),
    path("unordered-duplicates-crudv3-from-unordered-duplicates/<str:pk>/update/", views.UnorderedDuplicateUpdateFromUnorderedDuplicates.as_view(), name="tracker_unordered_update_from_unordered_duplicates"),
    path("removed-entries-update/<str:pk>/update/", views.RemoveDuplicateEntriesUpdateView.as_view(), name="removed_entries_update"),
    path("entries-complete-data/-update/<str:pk>/update/", views.CompleteDataUpdateView.as_view(), name="entries_complete_data_update"),
]