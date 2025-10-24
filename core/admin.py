from django.contrib import admin

# Register your models here.
from .models import SiteInfo

@admin.register(SiteInfo)
class SiteInfoAdmin(admin.ModelAdmin):
    list_display = ("title", "phone_number", "email")