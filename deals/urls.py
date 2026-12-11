from django.urls import path
from .views import index, detail, testimonial_add, subscribe

urlpatterns = [
    path('', index, name='index'),
    path('testimonial/add/', testimonial_add, name='testimonial_add'),
    path('detail/<int:id>', detail, name='detail'),
    path('subscribe/', subscribe, name='subscribe'),
]
