from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse

from .models import Deal, Donate, Slides, Testimonial, ContactMessage
from django.conf import settings
from django.core.mail import send_mail
from django.views.decorators.http import require_POST
from .models import Subscriber


def index(request):
    deals = Deal.objects.all()
    donates = Donate.objects.all()
    slides = Slides.objects.all()
    testimonials = Testimonial.objects.all()

    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("number", "").strip()
        message = request.POST.get("message", "").strip()
        photo = request.FILES.get("photo")

        if not name or not email or not phone or not message:
            return JsonResponse({
                "success": False,
                "message": "Please fill in all required fields."
            }, status=400)

        # Сохраняем контактные данные
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            message=message
        )

        # Создаём новый отзыв
        testimonial = Testimonial.objects.create(
            title=name,
            image=photo,
            description=message
        )

        return JsonResponse({
            "success": True,
            "title": testimonial.title,
            "description": testimonial.description,
            "image": testimonial.image.url if testimonial.image else ""
        })

    context = {
        'deals': deals,
        'donates': donates,
        'slides': slides,
        'testimonials': testimonials,
    }

    return render(request, 'index.html', context)


def detail(request, id):
    deal = get_object_or_404(Deal, id=id)

    return render(request, 'detail.html', {
        'deal': deal
    })


@require_POST
def subscribe(request):
    email = request.POST.get("email", "").strip()

    if not email:
        return JsonResponse({
            "success": False,
            "message": "Please enter your email."
        }, status=400)

    subscriber, created = Subscriber.objects.get_or_create(
        email=email
    )

    if not created:
        return JsonResponse({
            "success": False,
            "message": "This email is already subscribed."
        }, status=400)

    try:
        send_mail(
            subject="New Christmas Website Subscriber",
            message=f"A new person subscribed!\n\nEmail: {email}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )

        return JsonResponse({
            "success": True,
            "message": "You have subscribed successfully!"
        })

    except Exception as error:
        print("EMAIL ERROR:", str(error))

        return JsonResponse({
            "success": True,
            "message": "Subscription saved, but email notification could not be sent."
        })
