from django.db import models

# Create your models here.
class StudentAttendance(models.Model):
    name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20)
    is_present = models.BooleanField()
    date = models.DateField()
   

 