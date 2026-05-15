from django.urls import path
from .views import *

urlpatterns = [
    path('', home),
    path('document/<int:pk>/', detail),

    path('api/documents/', create_document),
    path('api/documents/all/', get_documents),
    path('api/documents/<int:pk>/', get_document),
    path('api/documents/<int:pk>/status/', document_status),
    path('api/documents/search/', search_documents),
]