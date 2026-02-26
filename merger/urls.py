from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('merge/', views.upload_and_merge, name='merge'),
    path('result/<int:pk>/', views.result, name='result'),
    path('download/<int:pk>/', views.download, name='download'),
    path('api/columns/', views.get_columns, name='get_columns'),
]
