from django.shortcuts import render
from .models import Deal, DonationPhoto, HeroSlide, Wish


def index(request):
    return render(request, 'index.html', {
        'deals': Deal.objects.all(),
        'hero_slides': HeroSlide.objects.all(),
        'donation_photos': DonationPhoto.objects.all(),
        'wishes': Wish.objects.all(),
    })


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})
