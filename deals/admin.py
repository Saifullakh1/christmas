from django.contrib import admin
from .models import DealsSection, Deal


@admin.register(DealsSection)
class DealsSectionAdmin(admin.ModelAdmin):
    list_display = ("title", "description")


@admin.register(Deal)
class DealAdmin(admin.ModelAdmin):
    list_display = ("title", "description", "image")