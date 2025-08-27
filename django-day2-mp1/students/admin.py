from django.contrib import admin

# Register your models here.
from .models import Student, Enrollment

class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1

class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields = ('name', 'email')
    inlines = [EnrollmentInline]

class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course_name', 'status')
    list_filter = ('status',)
    search_fields = ('student__name', 'course_name')

admin.site.register(Student, StudentAdmin)
admin.site.register(Enrollment, EnrollmentAdmin)