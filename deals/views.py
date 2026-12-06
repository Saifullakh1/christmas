from django.shortcuts import render, redirect
from .models import Deal, Wish
from .forms import WishForm

def index(request):
    if request.method == 'POST':
        form = WishForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = WishForm()

    deals = Deal.objects.all()
    wishes = Wish.objects.all().order_by('-data_of_wish')[:10]
    return render(request, 'index.html',
                  context={'deals': deals, 'wishes': wishes, 'form': form})