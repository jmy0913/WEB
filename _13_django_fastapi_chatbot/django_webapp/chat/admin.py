from django.contrib import admin
from .models import ChatMessage


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    """Admin interface for ChatMessage model"""
    
    list_display = ['id', 'session_id', 'message_type', 'content_preview', 'created_at']
    list_filter = ['session_id', 'message_type', 'created_at']
    search_fields = ['content', 'session_id']
    readonly_fields = ['created_at']
    ordering = ['-created_at']
    
    def content_preview(self, obj):
        """Show preview of message content"""
        return obj.content[:50] + "..." if len(obj.content) > 50 else obj.content
    content_preview.short_description = 'Message Content'
    
    def has_add_permission(self, request):
        """Disable adding new chat messages through admin"""
        return False
    
    def get_queryset(self, request):
        """Optimize queryset for admin interface"""
        return super().get_queryset(request).select_related() 