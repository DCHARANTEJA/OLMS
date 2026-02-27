from django.contrib import admin
from .models import Review

class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'course', 'rating', 'created_at')
    list_filter = ('rating',)
    search_fields = ('comment',)

admin.site.register(Review, ReviewAdmin)
