import os
import re
from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import RedirectURLMixin, redirect_to_login
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.decorators import method_decorator
from django.views.csrf import csrf_failure as django_csrf_failure
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_GET, require_POST
from django.views.generic import FormView
from .forms import GreetingForm, RegistrationForm
from .models import Deal, Donate, Notification, Slides, Testimonial
from django.core.paginator import Paginator
from django.db import transaction


@method_decorator([sensitive_post_parameters(), never_cache], name='dispatch')
class RegistrationView(RedirectURLMixin, FormView):
    template_name = 'registration/register.html'
    form_class = RegistrationForm
    next_page = 'index'

    @transaction.atomic
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs, next=self.get_redirect_url())

    def form_valid(self, form):
        login(self.request, form.save())
        return super().form_valid(form)


@never_cache
def csrf_failure(request, reason=''):
    retry_routes = {
        'login': ('login', ''),
        'register': ('register', ''),
        'logout': ('index', ''),
        'send_greeting': ('index', '#greetings'),
    }
    match = request.resolver_match
    retry = retry_routes.get(match.view_name) if match else None
    if retry is None:
        return django_csrf_failure(request, reason=reason)

    route, fragment = retry
    return render(request, 'form-expired.html', {'retry_url': reverse(route) + fragment}, status=403)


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
        return JsonResponse({'status': 'error', 'message': 'Please enter your name and message.'}, status=400)
    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({'status': 'error', 'message': 'Please enter email.'}, status=400)

    digits = re.sub(r'\D', '', phone)
    if not PHONE_RE.match(phone) or not 7 <= len(digits) <= 15:
        return JsonResponse({'status': 'error', 'message': 'Please enter phone number.'}, status=400)

    photo = request.FILES.get('photo')
    if photo:
        ext = os.path.splitext(photo.name)[1].lower()
        if ext not in PHOTO_EXTENSIONS or not (photo.content_type or '').startswith('image/'):
            return JsonResponse({'status': 'error', 'message': 'Photo must be JPG, PNG, GIF or WEBP.'}, status=400)
        if photo.size > PHOTO_MAX_SIZE:
            return JsonResponse({'status': 'error', 'message': 'Photo must be smaller than 5 MB.'}, status=400)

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


@require_POST
def send_greeting(request):
    greeting_url = f"{reverse('index')}#greetings"
    if not request.user.is_authenticated:
        return redirect_to_login(greeting_url)

    form = GreetingForm(request.POST)
    if not form.is_valid():
        messages.error(request, form.errors['email'][0])
        return redirect(greeting_url)

    User = get_user_model()
    email = form.cleaned_data['email'].lower()
    try:
        recipient = User.objects.get(email__iexact=email)
    except (User.DoesNotExist, User.MultipleObjectsReturned):
        messages.error(request, 'No account could be matched to this email address')
        return redirect(greeting_url)

    if recipient == request.user:
        messages.error(request, 'The Email Adress not find')
        return redirect(greeting_url)

    Notification.objects.create(
        recipient=recipient,
        sender=request.user,
        message='Mary Crismas',
        # message='с рождеством братуха ты проведешь остаток жизни на зоне',
    )
    messages.success(request, 'Your greeting was sent!')
    return redirect(greeting_url)


@login_required
@never_cache
@require_GET
def notifications(request):
    inbox = request.user.notifications
    page = Paginator(inbox.select_related('sender'), 20).get_page(request.GET.get('page'))
    displayed = list(page.object_list)
    unread_ids = [notification.pk for notification in displayed if not notification.is_read]
    inbox.filter(pk__in=unread_ids, is_read=False).update(is_read=True)

    return render(request, 'notifications.html', {'notifications': displayed, 'page_obj': page})


def detail(request, id):
    deal = Deal.objects.get(id=id)
    return render(request, 'detail.html', {"deal": deal})
