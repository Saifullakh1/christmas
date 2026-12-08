from django.shortcuts import render
from .models import Deal


def index(request):
    deals = Deal.objects.all()
    return render(request, 'index.html',
                  context={'deals': deals})


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})