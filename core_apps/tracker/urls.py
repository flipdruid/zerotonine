from django.contrib import admin
from django.urls import path, include
from core_apps.tracker import views

urlpatterns = [
    path("", views.GroupedNumberView.as_view(), name="tracker_home"),
    path("duplicates/", views.DuplicateNumberListView.as_view(), name="tracker_duplicate"),
    path("unordered-duplicates/", views.UnorderedDuplicateNumberListView.as_view(), name="tracker_unordered_duplicate"),
    path("unordered-duplicates-crud/", views.UnorderedDuplicateNumberListViewCRUD.as_view(), name="tracker_unordered_duplicate_crud"),
    path("unordered-duplicates-crud/<str:pk>/update/", views.UnorderedDuplicateUpdate.as_view(), name="tracker_unordered_update"),
    path("unordered-duplicates-crud-from-index/<str:pk>/update/", views.UnorderedDuplicateUpdateFromIndex.as_view(), name="tracker_unordered_update_from_index"),
]