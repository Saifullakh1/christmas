from django.contrib import admin
from .models import Deal, Donate, Testimonial, Subscribe
from deals.models import Slides

admin.site.register(Deal)
admin.site.register(Donate)
admin.site.register(Slides)
admin.site.register(Subscribe)

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('title', 'email', 'phone', 'description')
    search_fields = ('title', 'email', 'phone', 'description')
