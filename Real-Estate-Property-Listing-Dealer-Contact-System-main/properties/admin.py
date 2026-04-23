from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count
from .models import Property, PropertyImage, Inquiry


class PropertyImageInline(admin.TabularInline):
    """Inline admin for property images"""
    model = PropertyImage
    extra = 1
    readonly_fields = ['image_preview']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="100" />', obj.image.url)
        return "No Image"
    image_preview.short_description = "Preview"


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    """Admin configuration for Property model"""
    
    list_display = [
        'title', 'owner', 'city', 'property_type', 
        'formatted_price_display', 'status', 'is_featured', 'created_at'
    ]
    list_filter = ['status', 'property_type', 'city', 'is_featured', 'created_at']
    search_fields = ['title', 'description', 'address', 'owner__username']
    list_editable = ['status', 'is_featured']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [PropertyImageInline]
    actions = ['approve_properties', 'reject_properties', 'mark_featured']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'owner')
        }),
        ('Property Details', {
            'fields': ('property_type', 'price', 'bedrooms', 'bathrooms', 'area')
        }),
        ('Location', {
            'fields': ('city', 'address')
        }),
        ('Status', {
            'fields': ('status', 'is_featured')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def formatted_price_display(self, obj):
        return obj.formatted_price
    formatted_price_display.short_description = 'Price'
    
    @admin.action(description='Approve selected properties')
    def approve_properties(self, request, queryset):
        updated = queryset.update(status='approved')
        self.message_user(request, f'{updated} properties approved.')
    
    @admin.action(description='Reject selected properties')
    def reject_properties(self, request, queryset):
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} properties rejected.')
    
    @admin.action(description='Mark as featured')
    def mark_featured(self, request, queryset):
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'{updated} properties marked as featured.')


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    """Admin configuration for PropertyImage model"""
    
    list_display = ['property', 'image_preview', 'caption', 'uploaded_at']
    list_filter = ['uploaded_at']
    search_fields = ['property__title', 'caption']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover;" />', obj.image.url)
        return "No Image"
    image_preview.short_description = "Preview"


@admin.register(Inquiry)
class InquiryAdmin(admin.ModelAdmin):
    """Admin configuration for Inquiry model"""
    
    list_display = ['property', 'name', 'email', 'phone', 'is_read', 'created_at']
    list_filter = ['is_read', 'created_at']
    search_fields = ['property__title', 'name', 'email', 'message']
    list_editable = ['is_read']
    readonly_fields = ['created_at']
    actions = ['mark_as_read', 'mark_as_unread']
    
    @admin.action(description='Mark as read')
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'{updated} inquiries marked as read.')
    
    @admin.action(description='Mark as unread')
    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)
        self.message_user(request, f'{updated} inquiries marked as unread.')


# Customize admin site header
admin.site.site_header = "Real Estate Admin"
admin.site.site_title = "Real Estate Admin Portal"
admin.site.index_title = "Welcome to Real Estate Administration"
