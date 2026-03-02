from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('api/stats', views.api_stats, name='api_stats'),
    path('api/taches', views.api_taches, name='api_taches'),
    path('api/taches/<int:tid>', views.api_tache_detail, name='api_tache_detail'),
    path('api/messages', views.api_messages, name='api_messages'),
]
