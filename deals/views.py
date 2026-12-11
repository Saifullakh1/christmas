from datetime import datetime
import os
import re
from django.conf import settings
from django.core.mail import send_mail
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST
from .models import Deal, Donate, Slides, Testimonial


def index(request):
    deals = Deal.objects.all()
    donates = Donate.objects.all()
    slides = Slides.objects.all()
    testimonials = Testimonial.objects.all()

    now = datetime.now()
    next_year = now.year + 1
    new_year = datetime(next_year, 1, 1)
    time_left = new_year - now
    days_left = time_left.days
    hours_left = time_left.seconds // 3600
    minutes_left = (time_left.seconds % 3600) // 60

    return render(request, 'index.html', context={
        'deals': deals,
        'donates': donates,
        'slides': slides,
        'testimonials': testimonials,
        'next_year': next_year,
        'days_left': days_left,
        'hours_left': hours_left,
        'minutes_left': minutes_left,
    })


PHOTO_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
PHOTO_MAX_SIZE = 5 * 1024 * 1024
PHONE_RE = re.compile(r'^\+?[0-9\s\-()]{7,20}$')


@require_POST
def testimonial_add(request):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    phone = request.POST.get('number', '').strip()
    message = request.POST.get('message', '').strip()

    if not name or not message:
        return JsonResponse({
            'status': 'error',
            'message': 'Please enter your name and message.'
        }, status=400)

    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({
            'status': 'error',
            'message': 'Please enter email.'
        }, status=400)

    digits = re.sub(r'\D', '', phone)
    if not PHONE_RE.match(phone) or not 7 <= len(digits) <= 15:
        return JsonResponse({
            'status': 'error',
            'message': 'Please enter phone number.'
        }, status=400)

    photo = request.FILES.get('photo')
    if photo:
        ext = os.path.splitext(photo.name)[1].lower()
        if ext not in PHOTO_EXTENSIONS or not (photo.content_type or '').startswith('image/'):
            return JsonResponse({
                'status': 'error',
                'message': 'Photo must be JPG, PNG, GIF or WEBP.'
            }, status=400)

        if photo.size > PHOTO_MAX_SIZE:
            return JsonResponse({
                'status': 'error',
                'message': 'Photo must be smaller than 5 MB.'
            }, status=400)

    testimonial = Testimonial.objects.create(
        title=name[:500],
        description=message,
        email=email,
        phone=phone[:50],
        image=photo,
    )
    return JsonResponse({
        'status': 'success',
        'title': testimonial.title,
        'description': testimonial.description,
        'image': testimonial.image.url if testimonial.image else '',
    })


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})


@require_POST
def subscribe(request):
    email = request.POST.get('email', '').strip()

    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({
            'status': 'error',
            'message': 'Please email address.'
        }, status=400)

    try:
        send_mail(
            subject='Merry Christmas! 🎄',
            message=(
                'Happy New Year! \n\n'
                'I wish you good mark!'
            ),
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )

    except Exception as e:
        print("EMAIL ERROR:", repr(e))

        return JsonResponse({
            'status': 'error',
            'message': 'error'
        }, status=500)

    return JsonResponse({
        'status': 'success',
        'message': ' sent successfully!'
    })
