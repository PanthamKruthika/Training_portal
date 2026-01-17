from django.shortcuts import render
from . models import Course,Trainer,Student

# Create your views here.
def course_detail(request):
    courses = Course.objects.all()
    context = {
        'courses':courses
    }
    return render(request,'course.html',context)

def trainer_detail(request):
    trainers = Trainer.objects.all()
    context = {
        'trainers':trainers
    }
    return render(request,'trainer.html',context)

def student_detail(request):
    students = Student.objects.all()
    context = {
        'students' : students
    }
    return render(request,'student.html',context)