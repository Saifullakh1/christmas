from django.shortcuts import render, get_object_or_404
from .models import Deal, Donate, Slides, Testimonial, ContactMessage


def index(request):
    deals = Deal.objects.all()
    donates = Donate.objects.all()
    slides = Slides.objects.all()
    testimonials = Testimonial.objects.all()

    contact_success = False

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("number", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and phone and message:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                message=message
            )

            contact_success = True

    context = {
        'deals': deals,
        'donates': donates,
        'slides': slides,
        'testimonials': testimonials,
        'contact_success': contact_success,
    }

    return render(request, 'index.html', context)


def detail(request, id):
    deal = get_object_or_404(Deal, id=id)

    return render(request, 'detail.html', {
        'deal': deal
    })