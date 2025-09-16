from django.urls import path
from .views import FileListView, StorageStatsView, FileUploadView

urlpatterns = [
    path('list/', FileListView.as_view(), name='file-list'),
    path('stats/', StorageStatsView.as_view(), name='file-stats'),
    path('upload/', FileUploadView.as_view(), name='file-upload'),
]
