from django.contrib import admin
from .models import Land, Enquiry


@admin.register(Land)
class LandAdmin(admin.ModelAdmin):
    list_display = ['title', 'land_type', 'status', 'price', 'location', 'size_sqm', 'is_featured']
    list_filter = ['status', 'land_type', 'is_featured']
    list_editable = ['status', 'is_featured']
    search_fields = ['title', 'location']


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone', 'land', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    list_editable = ['is_read']
    readonly_fields = ['name', 'email', 'phone', 'land', 'message', 'created_at']
