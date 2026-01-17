from django.contrib import admin
from . models import Course,Trainer,Student
# Register your models here.

class CourseAdmin(admin.ModelAdmin):
    list_display=['id','course_name','duration_weeks']
    ordering=['id']
    search_fields= ['course_name']
    list_display_links = ['id','course_name']
    

class TrainerAdmin(admin.ModelAdmin):
    list_display = ['id','full_name','email','expertise']
    ordering=['id']
    list_filter=['expertise']
    search_fields=['full_name','email']
    list_display_links=['full_name']

class StudentAdmin(admin.ModelAdmin):
    list_display =['id','full_name','email','is_active','enrolled_course','trainer']
    ordering=['id']
    list_filter = ['trainer','is_active']
    search_fields =['full_name','email']
    list_display_links=['full_name','email']



admin.site.register(Course, CourseAdmin)
admin.site.register(Trainer, TrainerAdmin)
admin.site.register(Student, StudentAdmin)


