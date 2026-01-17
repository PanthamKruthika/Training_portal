from django.urls import path
from . import views

urlpatterns = [
    path('courses/', views.course_detail, name='course_detail'),
    path('students/', views.student_detail, name='student_detail'),
    path('trainers/', views.trainer_detail, name='trainer_detail')
]