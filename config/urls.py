"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from Portal import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.Home, name = "home"),
    path('Students/', views.Students, name = "students"),
    path('add_student/', views.add_student, name = "add_student"),
    path('Students/<int:student_id>/', views.student_detail, name = "student_details"),
    path('Students/<int:student_id>/edit', views.edit_student, name = "edit_student"),
    path('Students/<int:student_id>/delete', views.delete_student, name = "delete_student"),
    path('Courses/', views.Courses, name = "courses"),
    path('add_course/', views.add_course, name = "add_course"),
    path('Courses/<int:course_id>/', views.Course_detail, name = "course_details"),
    path('Courses/<int:course_id>/edit', views.edit_course, name = "edit_course"),
    path('Courses/<int:course_id>/delete', views.delete_course, name = "delete_course"),
    path('Enrollments/', views.enrollment_list, name = "enrollments"),
    path("Enrollments/<int:enrollment_id>/", views.enrollment_detail, name="enrollment_detail"),
    path('add_enrollment/', views.add_enrollment, name = "add_enrollment"),

]
