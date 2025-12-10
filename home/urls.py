from django.urls import path
from home import views

urlpatterns = [
    path('', views.index, name='index'),
    path('get-audio/', views.get_audio, name='get_audio'),
]
