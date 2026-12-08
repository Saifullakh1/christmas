from django.shortcuts import render
from .models import Deal, Donate


def index(request):
    deals = Deal.objects.all()
    donate = Donate.objects.all()

    return render(request, 'index.html',
                  context={'deals': deals, 'donate': donate})


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})