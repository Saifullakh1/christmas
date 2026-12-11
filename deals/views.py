from django.contrib import messages
from django.shortcuts import redirect, render
from .models import Deal, Donate, Slides, Testimonial


def index(request):
    deals = Deal.objects.all()
    donates = Donate.objects.all()
    slides = Slides.objects.all()
    testimonials = Testimonial.objects.all()
    return render(request, 'index.html', context={
        'deals': deals,
        'donates': donates,
        'slides': slides,
        'testimonials': testimonials,
    })


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})


def subscribe(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        if email:
            # Если добавишь модель подписчиков, сохранение будет здесь:
            # Subscriber.objects.get_or_create(email=email)
            messages.success(request, 'Подписка оформлена!')
        else:
            messages.error(request, 'Введите корректный email.')
    return redirect(request.META.get('HTTP_REFERER', 'index'))