# files/migrations/000X_populate_file_fields.py
from django.db import migrations
import hashlib
import os

def populate_file_fields(apps, schema_editor):
    File = apps.get_model('files', 'File')
    for f in File.objects.all():
        updated = False

        # Populate file_type if empty
        if not f.file_type:
            _, ext = os.path.splitext(f.name)
            f.file_type = ext[1:].lower() if ext else 'unknown'
            updated = True

        # Populate file_hash if empty
        if not f.file_hash:
            # NOTE: We cannot access the actual file content here since there's no FileField
            # So we can generate a hash from the name + size as a fallback
            hash_input = f"{f.name}{f.size}".encode('utf-8')
            f.file_hash = hashlib.sha256(hash_input).hexdigest()
            updated = True

        if updated:
            f.save()

class Migration(migrations.Migration):

    dependencies = [
        ('files', '0004_file_file_alter_file_file_type_alter_file_size'),
    ]

    operations = [
        migrations.RunPython(populate_file_fields),
    ]
