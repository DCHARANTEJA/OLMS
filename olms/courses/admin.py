from django.contrib import admin
from .models import Course, Module, Lecture

class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'level', 'created_at', 'is_published')
    list_filter = ('is_published', 'level')
    search_fields = ('title', 'description')

admin.site.register(Course, CourseAdmin)
admin.site.register(Module)
admin.site.register(Lecture)
