from django.contrib import admin
from .models import Task


# Register your models here.
@admin.register(Task)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('title', 'priority','due_date','created_at')
