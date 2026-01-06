from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'priority', 'competed', 'due_date', 'created_at']
    list_filter = ['priority', 'competed']
    search_fields = ['title']
