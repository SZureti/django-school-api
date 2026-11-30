from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from .validators import (
    validate_combination_format,
    validate_name_format,
    validate_school_email,
)


class Student(models.Model):
    name = models.CharField(max_length=255, validators=[validate_name_format])
    student_email = models.EmailField(
        max_length=255, unique=True, validators=[validate_school_email]
    )
    personal_email = models.EmailField(
        max_length=255, unique=True, null=True, blank=True
    )
    locker_number = models.IntegerField(
        unique=True,
        default=110,
        validators=[MinValueValidator(1), MaxValueValidator(200)],
    )
    locker_combination = models.CharField(
        max_length=255, default="12-12-12", validators=[validate_combination_format]
    )
    good_student = models.BooleanField(default=True)
    subjects = models.ManyToManyField(
        "subject_app.Subject", related_name="students", blank=True
    )

    def __str__(self):
        return f"{self.name} - {self.student_email} - {self.locker_number}"

    def locker_reassignment(self, new_locker_number):
        self.locker_number = new_locker_number
        self.save()

    def student_status(self, status):
        self.good_student = status
        self.save()

    def add_subject(self, subject_id):
        if self.subjects.count() < 8:
            self.subjects.add(subject_id)
        else:
            raise Exception("This students class schedule is full!")

    def remove_subject(self, subject_id):
        if self.subjects.count() > 0:
            self.subjects.remove(subject_id)
        else:
            raise Exception("This students class schedule is empty!")
