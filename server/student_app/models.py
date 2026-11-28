from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=255)
    student_email = models.EmailField(max_length=255, unique=True)
    personal_email = models.EmailField(
        max_length=255, unique=True, null=True, blank=True
    )
    locker_number = models.IntegerField(unique=True, default=110)
    locker_combination = models.CharField(max_length=255, default="12-12-12")
    good_student = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.student_email} - {self.locker_number}"

    def locker_reassignment(self, new_locker_number):
        self.locker_number = new_locker_number
        self.save()

    def student_status(self, status):
        self.good_student = status
        self.save()
