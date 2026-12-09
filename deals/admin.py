from django.contrib import admin
from .models import Deal, Donate, Testimonial
from deals.models import Slides

admin.site.register(Deal)
admin.site.register(Donate)
admin.site.register(Slides)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('title', 'email', 'phone', 'description')
    search_fields = ('title', 'email', 'phone', 'description')
