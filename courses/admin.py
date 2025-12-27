from django.contrib import admin
from .models import Course

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_free', 'price')
    list_filter = ('is_free',)
    search_fields = ('title', 'description')
