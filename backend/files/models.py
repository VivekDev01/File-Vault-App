from django.db import models
import hashlib
import os

def upload_to(instance, filename):
    return f'uploads/{filename}'

class File(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to=upload_to)
    file_hash = models.CharField(max_length=64, unique=True)
    file_type = models.CharField(max_length=50)
    size = models.PositiveIntegerField()
    uploaded_at = models.DateTimeField(auto_now_add=True)
    reference_count = models.PositiveIntegerField(default=1)

    def save(self, *args, **kwargs):
        if not self.file_hash:
            self.file.seek(0)
            file_data = self.file.read()
            self.file_hash = hashlib.sha256(file_data).hexdigest()
            self.size = self.file.size
            self.file_type = os.path.splitext(self.file.name)[1].lower()
        super().save(*args, **kwargs)
