from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import FileResponse
from django.conf import settings
from django.shortcuts import get_object_or_404
from .models import Dataset
from .serializers import DatasetSerializer, DatasetListSerializer, UserSerializer
from .utils import parse_csv_data, generate_pdf_report
import json
import os


@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    """Register a new user"""
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')

    if not username or not password:
        return Response(
            {'error': 'Username and password are required'},
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(username=username).exists():
        return Response(
            {'error': 'Username already exists'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_user(username=username, password=password, email=email)
    return Response(
        {'message': 'User created successfully', 'user': UserSerializer(user).data},
        status=status.HTTP_201_CREATED
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def login_user(request):
    """Login user"""
    username = request.data.get('username')
    password = request.data.get('password')

    user = authenticate(username=username, password=password)
    if user:
        login(request, user)
        return Response({
            'message': 'Login successful',
            'user': UserSerializer(user).data
        })
    return Response(
        {'error': 'Invalid credentials'},
        status=status.HTTP_401_UNAUTHORIZED
    )


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    """Get current user info"""
    return Response(UserSerializer(request.user).data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def download_dataset_pdf(request, pk):
    """Generate and download PDF report"""
    dataset = get_object_or_404(Dataset, pk=pk, user=request.user)
    
    media_root = settings.MEDIA_ROOT
    os.makedirs(media_root, exist_ok=True)
    
    pdf_filename = f"report_{dataset.id}_{dataset.filename.replace('.csv', '')}.pdf"
    pdf_path = os.path.join(media_root, pdf_filename)
    
    try:
        from .utils import generate_pdf_report
        generate_pdf_report(dataset, pdf_path)
        
        response = FileResponse(
            open(pdf_path, 'rb'),
            content_type='application/pdf'
        )
        response['Content-Disposition'] = f'attachment; filename="{pdf_filename}"'
        return response
    except Exception as e:
        return Response(
            {'error': f'Error generating PDF: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


class DatasetViewSet(viewsets.ModelViewSet):
    serializer_class = DatasetSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Dataset.objects.filter(user=self.request.user)[:5]

    def get_serializer_class(self):
        if self.action == 'list':
            return DatasetListSerializer
        return DatasetSerializer

    @action(detail=False, methods=['post'])
    def upload(self, request):
        """Upload and process CSV file"""
        if 'file' not in request.FILES:
            return Response(
                {'error': 'No file provided'},
                status=status.HTTP_400_BAD_REQUEST
            )

        csv_file = request.FILES['file']
        
        if not csv_file.name.endswith('.csv'):
            return Response(
                {'error': 'File must be a CSV'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            analysis = parse_csv_data(csv_file)
            
            dataset = Dataset.objects.create(
                user=request.user,
                filename=csv_file.name,
                total_count=analysis['total_count'],
                avg_flowrate=analysis['avg_flowrate'],
                avg_pressure=analysis['avg_pressure'],
                avg_temperature=analysis['avg_temperature'],
                equipment_distribution=json.dumps(analysis['equipment_distribution']),
                raw_data=json.dumps(analysis['raw_data'])
            )
            
            datasets = Dataset.objects.filter(user=request.user).order_by('-uploaded_at')
            if datasets.count() > 5:
                datasets[5:].delete()

            return Response(
                DatasetSerializer(dataset).data,
                status=status.HTTP_201_CREATED
            )

        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )

    @action(detail=True, methods=['get'], url_path='download-pdf', url_name='download-pdf')
    def download_pdf(self, request, pk=None):
        """Generate and download PDF report"""
        dataset = self.get_object()
        
        media_root = settings.MEDIA_ROOT
        os.makedirs(media_root, exist_ok=True)
        
        pdf_filename = f"report_{dataset.id}_{dataset.filename.replace('.csv', '')}.pdf"
        pdf_path = os.path.join(media_root, pdf_filename)
        
        try:
            generate_pdf_report(dataset, pdf_path)
            
            response = FileResponse(
                open(pdf_path, 'rb'),
                content_type='application/pdf'
            )
            response['Content-Disposition'] = f'attachment; filename="{pdf_filename}"'
            return response
        except Exception as e:
            return Response(
                {'error': f'Error generating PDF: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=False, methods=['get'])
    def history(self, request):
        """Get last 5 datasets"""
        datasets = Dataset.objects.filter(user=request.user)[:5]
        serializer = DatasetListSerializer(datasets, many=True)
        return Response(serializer.data)
