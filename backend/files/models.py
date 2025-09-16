from django.db import models
import hashlib
import os

def upload_to(instance, filename):
    return f'uploads/{filename}'

class File(models.Model):
    name = models.CharField(max_length=255)
    file = models.FileField(upload_to=upload_to, null=True, blank=True)
    file_hash = models.CharField(max_length=64, unique=True, null=True, blank=True)
    file_type = models.CharField(max_length=50, null=True, blank=True)
    size = models.BigIntegerField(null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    reference_count = models.PositiveIntegerField(default=1)

    def save(self, *args, **kwargs):
        if self.file and not self.file_hash:
            self.file.seek(0)
            file_data = self.file.read()
            self.file_hash = hashlib.sha256(file_data).hexdigest()
            self.size = self.file.size
            self.file_type = os.path.splitext(self.file.name)[1].lower().replace('.', '')
            self.file.seek(0)  

        if not self.file_type and self.name:
            self.file_type = os.path.splitext(self.name)[1].lower().replace('.', '')

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
