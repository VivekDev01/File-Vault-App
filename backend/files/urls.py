from django.urls import path
from .views import FileUploadView, FileListView, StorageStatsView

urlpatterns = [
    path('upload/', FileUploadView.as_view(), name='file-upload'),
]

urlpatterns += [
    path('list/', FileListView.as_view(), name='file-list'),
]

urlpatterns += [
    path('stats/', StorageStatsView.as_view(), name='file-stats'),
]