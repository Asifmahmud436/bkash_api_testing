from django.contrib import admin
from .models import IceCream

@admin.register(IceCream)
class IceCreamAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'is_available']
