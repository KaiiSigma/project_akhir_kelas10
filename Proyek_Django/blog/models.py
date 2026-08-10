from django.db import models

class Note(models.Model):
    title = models.CharField(max_length=200) # Judul Catatan
    content = models.TextField()             # Isi Catatan
    created_at = models.DateTimeField(auto_now_add=True) # Tanggal Otomatis

    def __str__(self):
        return self.title