from django.db import models

# Create your models here.
class Student(models.Model):
  First_name = models.CharField(max_length = 200)
  Last_name = models.CharField(max_length = 200)
  Email = models.EmailField()
  date_of_birth = models.DateField()

  def __str__(self):
    return f'{self.First_name} {self.Last_name}'
  
class Course(models.Model):
  Course_code = models.IntegerField()
  Course_name = models.CharField(max_length = 200)
  credits = models.IntegerField()
  Instructor = models.CharField()
  Course_Description = models.CharField(max_length = 200,)

  def __str__(self):
    return f'{self.Course_name} {self.Course_code}'
  
class Enrollment(models.Model):
  student = models.ForeignKey(Student, on_delete = models.CASCADE)
  course = models.ForeignKey(Course, on_delete = models.CASCADE)
  Enrollment_date = models.DateTimeField()
  Grade = models.CharField(null = True)

  def __str__(self):
    return f"{self.student}'s Enrollment"