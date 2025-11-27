from django.urls import path
from . import views

urlpatterns = [
    path('', views.index_view, name='index'),
    path('inscription/', views.inscription_view, name='inscription'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('virements/', views.virements_view, name='virements'),
    path('cartes/', views.cartes_view, name='cartes'),
    path('factures/', views.factures_view, name='factures'),
    path('profile/', views.profile_view, name='profile'),
    path('parametres/', views.parametres_view, name='parametres'),
    path('test-ocr/', views.test_ocr_view, name='test_ocr'),
    
    # API endpoints
    path('api/upload-document/', views.upload_document_image, name='upload_document'),
    path('api/upload-cin/', views.upload_cin_image, name='upload_cin'),
    path('api/chatbot/', views.chatbot_view, name='chatbot'),
]