
from django.contrib import admin
from .models import Deal, Donate, Slides, Testimonial, ContactMessage
from .models import Deal, Donate, Slides, Testimonial, ContactMessage, Subscriber


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'subtitle')


@admin.register(Donate)
class DonateAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')


@admin.register(Slides)
class SlidesAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('created_at',)
    readonly_fields = ('created_at',)

@admin.register(Subscriber)
class SubscriberAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'created_at')
    search_fields = ('email',)
    list_filter = ('created_at',)
