from django.contrib import admin
from .models import MergeSession

@admin.register(MergeSession)
class MergeSessionAdmin(admin.ModelAdmin):
    list_display = ['id', 'file1_name', 'file2_name', 'column_used', 'common_rows', 'created_at']
    list_filter = ['created_at']
    readonly_fields = ['created_at']
