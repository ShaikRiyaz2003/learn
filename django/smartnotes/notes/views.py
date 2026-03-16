from django.shortcuts import render
from django.http import Http404
from .models import Note

def list(request):
    all_notes = Note.objects.all()
    return render(request, 'notes/list.html', {'all_notes': all_notes})

def detail(request, note_id):
    try:
        note = Note.objects.get(id=note_id)
    except Note.DoesNotExist:
        raise Http404("Note does not exist")
    return render(request, 'notes/detail.html', {'note': note})
