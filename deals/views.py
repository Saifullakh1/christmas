from django.shortcuts import render
from .models import DealsSection, Deal

def index(request):
    section = DealsSection.objects.first()
    deals = Deal.objects.all()
    context = {
        "deals_section": section,
        "deals": deals,
    }
    return render(request, "index.html", context)