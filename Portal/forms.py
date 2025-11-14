from django import forms
from .models import Student, Course, Enrollment

class Studentform(forms.ModelForm):
  class Meta:
    model = Student
    fields = "__all__"

class Courseform(forms.ModelForm):
  class Meta:
    model = Course
    fields = "__all__"

class Enrollmentform(forms.ModelForm):
  class Meta:
    model = Enrollment
    fields = "__all__"

