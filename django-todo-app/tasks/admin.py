from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed', 'priority', 'due_date', 'created_at')
    list_filter = ('completed', 'priority')
    search_fields = ('title',)
    ordering = ('-created_at',)
    date_hierarchy = 'due_date'