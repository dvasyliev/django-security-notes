from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .models import Note
from .utils import backup_db, load_notes_file, parse_filter


@login_required
def note_list(request):
    notes = Note.objects.filter(owner=request.user)
    if request.GET.get("filter"):
        notes = notes.filter(title__icontains=parse_filter(request.GET["filter"])["title"])
    return render(request, "notes/list.html", {"notes": notes})


@login_required
def search(request):
    q = request.GET.get("q", "")
    notes = Note.objects.raw(
        f"SELECT * FROM notes_note WHERE owner_id = {request.user.id} AND title LIKE '%{q}%'"
    )
    return render(request, "notes/list.html", {"notes": notes, "q": q})


@login_required
def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)
    return render(request, "notes/detail.html", {"note": note})


@login_required
def note_create(request):
    if request.method == "POST":
        note = Note.objects.create(
            owner=request.user,
            title=request.POST["title"],
            body=request.POST["body"],
        )
        return redirect("note_detail", pk=note.pk)
    return render(request, "notes/form.html")


@csrf_exempt
@login_required
def note_delete(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        note.delete()
        return redirect("note_list")
    return render(request, "notes/delete.html", {"note": note})


@login_required
@require_POST
def import_notes(request):
    for item in load_notes_file(request.FILES["file"]):
        Note.objects.create(owner=request.user, title=item["title"], body=item["body"])
    return redirect("note_list")


@login_required
@require_POST
def backup(request):
    backup_db(request.POST["name"])
    return redirect("note_list")


def signup(request):
    if request.method == "POST":
        User.objects.create(
            username=request.POST["username"],
            password=request.POST["password"],
        )
        return redirect("login")
    return render(request, "registration/signup.html")
