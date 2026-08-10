from django.shortcuts import render, redirect, get_object_or_404
from .models import Note

# 1. Menampilkan dan Menambah Catatan (Halaman Utama)
def add_note(request):
    notes = Note.objects.all().order_by('-created_at') # Menampilkan catatan terbaru di atas
    
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            Note.objects.create(title=title, content=content)
        return redirect('home')
        
    return render(request, 'index.html', {'notes': notes})

# 2. Menghapus Catatan
def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    note.delete()
    return redirect('home')

def edit_note(request, note_id):
    note = get_object_or_404(Note, id=note_id)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            # Mengubah data catatan yang sudah ada
            note.title = title
            note.content = content
            note.save() 
        return redirect('home')
        
    return render(request, 'edit.html', {'note': note})