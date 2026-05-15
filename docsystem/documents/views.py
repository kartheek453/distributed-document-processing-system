from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Document
from .serializers import DocumentSerializer
from .utils import process_document
import threading

def home(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        if not title or not content:
            return render(request, 'index.html', {
                'documents': Document.objects.all(),
                'error': 'Title and content are required'
    })

        document = Document.objects.create(
            title=title,
            content=content
        )

        thread = threading.Thread(
            target=process_document,
            args=(document.id,)
        )

        thread.start()

        return redirect('/')

    documents = Document.objects.all().order_by('-id')

    return render(request, 'index.html', {
        'documents': documents
    })

def detail(request, pk):
    document = get_object_or_404(Document, id=pk)
    return render(request, 'detail.html', {
        'document': document
    })

@api_view(['POST'])
def create_document(request):
    serializer = DocumentSerializer(data=request.data)

    if serializer.is_valid():
        document = serializer.save()

        thread = threading.Thread(
            target=process_document,
            args=(document.id,)
        )

        thread.start()

        return Response(serializer.data)

    return Response(serializer.errors)

@api_view(['GET'])
def get_documents(request):
    documents = Document.objects.all()

    serializer = DocumentSerializer(documents, many=True)

    return Response(serializer.data)

@api_view(['GET'])
def get_document(request, pk):
    document = get_object_or_404(Document, id=pk)
    serializer = DocumentSerializer(document)

    return Response(serializer.data)

@api_view(['GET'])
def document_status(request, pk):
    document = get_object_or_404(Document, id=pk)

    return Response({
        'status': document.status
    })

@api_view(['GET'])
def search_documents(request):
    query = request.GET.get('q')

    documents = Document.objects.filter(content__icontains=query)

    serializer = DocumentSerializer(documents, many=True)

    return Response(serializer.data)