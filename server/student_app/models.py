from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=255)
    student_email = models.EmailField(max_length=255)
    personal_email = models.EmailField(max_length=255, null=True, blank=True)
    locker_number = models.IntegerField()
    locker_combination = models.CharField(max_length=255)
    good_student = models.BooleanField()
