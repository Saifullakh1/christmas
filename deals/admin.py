
from django.contrib import admin
from .models import Deal, Donate, Slides, Testimonial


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
