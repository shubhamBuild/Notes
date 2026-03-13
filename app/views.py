from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Notes


def home(request):
    notes = Notes.objects.all()
    if request.method == "POST":
        note = request.POST.get('note')
        # Notes.objects.create(note=note)
        NoteObj = Notes(note=note)
        NoteObj.save()
        # print(note)
        return redirect('/')

    return render(request, 'index.html', {'notes':notes})


def viewnotes(request):

    notes = Notes.objects.all()

    return render(request, 'viewnotes.html', {'notes': notes})


def deleteNote(request, id):
    try:

        note = Notes.objects.get(id=id)
        note.delete()
        return JsonResponse({"response":"Okay"})
    except:
        return  JsonResponse({"response":"Error"})
    
