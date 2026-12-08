from django.contrib import admin
from .models import Deal, DonationPhoto, HeroSlide, Wish


admin.site.register(Deal)


@admin.register(HeroSlide, DonationPhoto)
class HomepagePhotoAdmin(admin.ModelAdmin):
    fields = ("image",)


@admin.register(Wish)
class WishAdmin(admin.ModelAdmin):
    list_display = ("__str__", "author")
    search_fields = ("text", "author")
