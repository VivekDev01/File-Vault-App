from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from .models import File
import hashlib
from django.utils.dateparse import parse_datetime
from django.db.models import Sum

class FileListView(View):
    def get(self, request):
        files = File.objects.all()
        
        # Search by filename
        search = request.GET.get('search')
        if search:
            files = files.filter(name__icontains=search)
        
        # Filter by file type
        file_type = request.GET.get('file_type')
        if file_type:
            files = files.filter(file_type=file_type.lower())
        
        # Filter by size range
        min_size = request.GET.get('min_size')
        max_size = request.GET.get('max_size')
        if min_size:
            files = files.filter(size__gte=int(min_size))
        if max_size:
            files = files.filter(size__lte=int(max_size))
        
        # Filter by upload date
        start_date = request.GET.get('start_date')
        end_date = request.GET.get('end_date')
        if start_date:
            files = files.filter(uploaded_at__gte=start_date)
        if end_date:
            files = files.filter(uploaded_at__lte=end_date)
        
        # Serialize
        result = []
        for file in files:
            result.append({
                'id': file.id,
                'name': file.name,
                'file_type': file.file_type,
                'size': file.size,
                'uploaded_at': file.uploaded_at,
                'reference_count': file.reference_count
            })
        
        return JsonResponse(result, safe=False)


@method_decorator(csrf_exempt, name='dispatch')
class FileUploadView(View):
    def post(self, request):
        uploaded_file = request.FILES.get('file')
        if not uploaded_file:
            return JsonResponse({'error': 'No file uploaded'}, status=400)

        # Calculate hash
        file_data = uploaded_file.read()
        file_hash = hashlib.sha256(file_data).hexdigest()
        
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
            new_file = File.objects.create(
                name=uploaded_file.name,
                file=uploaded_file,
                file_hash=file_hash,
                file_type=uploaded_file.name.split('.')[-1],
                size=uploaded_file.size
            )
            return JsonResponse({
                'message': 'File uploaded successfully',
                'file_id': new_file.id
            })


class StorageStatsView(View):
    def get(self, request):
        total_size = File.objects.aggregate(Sum('size'))['size__sum'] or 0
        total_references = File.objects.aggregate(Sum('reference_count'))['reference_count__sum'] or 0
        saved_space = total_size * (total_references - File.objects.count())
        
        return JsonResponse({
            'total_size': total_size,
            'total_references': total_references,
            'file_count': File.objects.count(),
            'saved_space': saved_space
        })