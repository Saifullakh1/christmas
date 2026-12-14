
from django.urls import path
from . import views


urlpatterns = [
    path('', views.index, name='index'),
    path('deal/<int:id>/', views.detail, name='detail'),
    path('subscribe/', views.subscribe, name='subscribe'),
]
