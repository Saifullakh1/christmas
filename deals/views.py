from django.shortcuts import render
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
        'testimonials': testimonials
        
    })


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})