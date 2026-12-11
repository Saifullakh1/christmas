from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from .views import RegistrationView, detail, index, notifications, send_greeting, testimonial_add


urlpatterns = [
    path('', index, name='index'),
    path('register/', RegistrationView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('notifications/', notifications, name='notifications'),
    path('greetings/send/', send_greeting, name='send_greeting'),
    path('testimonial/add/', testimonial_add, name='testimonial_add'),
    path('detail/<int:id>', detail, name='detail')
]
