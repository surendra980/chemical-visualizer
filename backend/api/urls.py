from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DatasetViewSet, register_user, login_user, current_user, download_dataset_pdf

router = DefaultRouter()
router.register(r'datasets', DatasetViewSet, basename='dataset')

urlpatterns = [
    path('auth/register/', register_user, name='register'),
    path('auth/login/', login_user, name='login'),
    path('auth/me/', current_user, name='current-user'),
    path('datasets/<int:pk>/download-pdf/', download_dataset_pdf, name='dataset-download-pdf'),
    path('', include(router.urls)),
]
