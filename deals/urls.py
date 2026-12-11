from django.urls import path
from .views import index, detail, subscribe


urlpatterns = [
    path('', index, name='index'),
    path('detail/<int:id>', detail, name='detail'),
    path('subscribe/', subscribe, name='subscribe'),
]