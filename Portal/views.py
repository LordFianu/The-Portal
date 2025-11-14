from django.shortcuts import redirect, render, get_object_or_404
from django.http import HttpResponse
from .models import Student, Course, Enrollment
from .forms import Studentform, Courseform, Enrollmentform


# Create your views here.
def Home(request):
  total_students = Student.objects.count()
  total_courses = Course.objects.count()
  enrollment_count = Enrollment.objects.count()
  context = {
    "student_count": total_students,
    "course_count": total_courses,
    "enrollment_count": enrollment_count
            }
  return render (request, "Portal/Home.html", context)

def Students(request):
  students = Student.objects.all()
  context = {
    "students" : students
  }
  return render(request, "Portal/students.html", context) 

def student_detail(request, student_id):
  student = get_object_or_404(Student, id=student_id)
  enrollments = Enrollment.objects.filter(student = student)

  context = {
    "student" : student,
    "enrollment" : enrollments,
    "total_courses" : enrollments.count()
  }
  return render(request, "Portal/student_detail.html", context)

def add_student(request):
  if request.method == "POST":
    form = Studentform(request.POST)
    if form.is_valid():
      form.save()
      return redirect("students")
  else:
    form = form = Studentform()
    context = {
    "form": form
    }
  return render (request, "Portal/add_student.html", context)

def edit_student(request, student_id):
  student = get_object_or_404(Student, id=student_id)
  if request.method == "POST":
    form = Studentform(request.POST, instance=student)
    if form.is_valid():
      form.save()
      return redirect("students", student_id)
  else:
    form = Studentform(instance=student)
    context = {
      "form": form,
      "student": student,
     }
  return render (request, "Portal/edit_student.html", context)

def delete_student(request, student_id):
  student = get_object_or_404(Student, id=student_id)
  context = {
    "student" : student
            }
  if request.method =="POST":
    student.delete()
    return redirect("students")
  return render(request, "Portal/confirm_delete.html", context)

def Courses(request):
  courses = Course.objects.all()
  context = {
    "courses" : courses
    
  }
  return render(request, "Portal/courses.html", context) 

def Course_detail(request, course_id):
  courses = get_object_or_404(Course, id=course_id)
  enrollments = Enrollment.objects.filter(course = courses)

  context = {
    "course" : courses,
    "enrollments":enrollments,
    "total_enrollments" : enrollments.count()
            }
  return render(request, "Portal/course_detail.html", context) 

def add_course(request):
  if request.method == "POST":
    form = Courseform(request.POST)
    if form.is_valid():
      form.save()
      return redirect("courses")
  else:
    form = form = Courseform()
    context = {
    "form": form
    }
  return render (request, "Portal/add_course.html", context)

def edit_course(request, course_id):
  course = get_object_or_404(Course, id=course_id)
  if request.method == "POST":
    form = Courseform(request.POST, instance=course)
    if form.is_valid():
      form.save()
      return redirect("courses")
  else:
    form = Courseform(instance=course)
    context = {
      "form": form,
      "course": course,
     }
  return render (request, "Portal/edit_course.html", context)

def delete_course(request, course_id):
  course = get_object_or_404(Course, id=course_id)
  context = {
    "course" : course
            }
  if request.method =="POST":
    course.delete()
    return redirect("courses")
  return render(request, "Portal/delete_course.html", context)

def enrollment_list(request):
  enrollments = Enrollment.objects.select_related('student', 'course')
  
  context = {
    'enrollments': enrollments

  }
  return render(request, 'Portal/enrollments.html', context)

def enrollment_detail(request, enrollment_id):
  enrollment = get_object_or_404(Enrollment, id=enrollment_id)

  context = {
      "enrollment": enrollment,
      "student": enrollment.student,
      "course": enrollment.course,
    }
  return render(request, "Portal/enrollment_detail.html", context)

def add_enrollment(request):
  if request.method == "POST":
    form = Enrollmentform(request.POST)
    if form.is_valid():
      form.save()
      return redirect("enrollments")
  else:
    form = form = Enrollmentform()
    context = {
    "form": form
    }
  return render (request, "Portal/add_enrollment.html", context)