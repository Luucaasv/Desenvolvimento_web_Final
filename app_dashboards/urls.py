"""
URLs da aplicação dashboard
"""
from django.urls import path
from . import views

app_name = 'app_dashboards'

urlpatterns = [
    path('', views.dashboard, name='index'),
    path('exportar/', views.exportar_csv, name='exportar_csv'),
]
