from django.contrib import admin

# Register your models here.
from .models import Course

class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'level')
    search_fields = ('title',)
    list_filter = ('level',)

admin.site.register(Course, CourseAdmin)