from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from .models import File
import hashlib
import os
from django.db.models import Sum, Count
import mimetypes

def calculate_hash(file_obj):
    sha256 = hashlib.sha256()
    for chunk in file_obj.chunks():
        sha256.update(chunk)
    return sha256.hexdigest()


class FileListView(View):
    def get(self, request):
        files = File.objects.all()

        name = request.GET.get('name')
        file_type = request.GET.get('file_type')
        min_size = request.GET.get('min_size')
        max_size = request.GET.get('max_size')
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')

        print(request.GET.get('file_type')) 
        if name:
            files = files.filter(name__icontains=name)
        if file_type:
            file_type = file_type.lower().lstrip('.') 
            files = files.filter(file_type__iexact=file_type)
        if min_size and min_size.isdigit():
            files = files.filter(size__gte=int(min_size))
        if max_size and max_size.isdigit():
            files = files.filter(size__lte=int(max_size))
        if start_date:
            files = files.filter(uploaded_at__date__gte=start_date)
        if end_date:
            files = files.filter(uploaded_at__date__lte=end_date)

        files_data = list(files.values(
            'id', 'name', 'file_type', 'size', 'uploaded_at', 'reference_count'
        ))

        return JsonResponse(files_data, safe=False)


@method_decorator(csrf_exempt, name='dispatch')
class FileUploadView(View):
    def post(self, request):
        uploaded_file = request.FILES.get('file')
        if not uploaded_file:
            return JsonResponse({'error': 'No file uploaded'}, status=400)

        file_hash = calculate_hash(uploaded_file)

        try:
            existing_file = File.objects.get(file_hash=file_hash)
            existing_file.reference_count += 1
            existing_file.save()
            return JsonResponse({
                'message': 'Duplicate file, reference count increased',
                'file_id': existing_file.id
            })
        except File.DoesNotExist:
            uploaded_file.seek(0)

            mime_type, _ = mimetypes.guess_type(uploaded_file.name)
            file_type = mime_type or 'application/octet-stream'

            new_file = File(
                name=uploaded_file.name,
                file_type=file_type,
                size=uploaded_file.size,
                file_hash=file_hash,
                file=uploaded_file 
            )
            new_file.save()

            return JsonResponse({
                'message': 'File uploaded successfully',
                'file_id': new_file.id
            })


class StorageStatsView(View):
    def get(self, request):
        agg = File.objects.aggregate(
            total_size=Sum('size'),
            total_references=Sum('reference_count'),
            file_count=Count('id')
        )
        total_size = agg['total_size'] or 0
        total_references = agg['total_references'] or 0
        file_count = agg['file_count'] or 0
        saved_space = total_size * (total_references - file_count)

        return JsonResponse({
            'total_size': total_size,
            'total_references': total_references,
            'file_count': file_count,
            'saved_space': saved_space
        })
