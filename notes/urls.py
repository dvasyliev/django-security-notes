from django.urls import path

from . import views

urlpatterns = [
    path("", views.note_list, name="note_list"),
    path("search/", views.search, name="search"),
    path("notes/new/", views.note_create, name="note_create"),
    path("notes/import/", views.import_notes, name="import_notes"),
    path("notes/backup/", views.backup, name="backup"),
    path("notes/<int:pk>/", views.note_detail, name="note_detail"),
    path("notes/<int:pk>/delete/", views.note_delete, name="note_delete"),
    path("accounts/signup/", views.signup, name="signup"),
]
