from .forms import GreetingForm


def account_navigation(request):
    if not request.user.is_authenticated:
        return {}

    return {
        'greeting_form': GreetingForm(auto_id='greeting-%s'),
        'unread_notification_count': request.user.notifications.filter(is_read=False).count(),
    }
