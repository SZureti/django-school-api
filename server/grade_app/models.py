from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

from student_app.models import Student
from subject_app.models import Subject


class Grade(models.Model):
    grade = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=100,
        validators=[MinValueValidator(0.00), MaxValueValidator(100.00)],
    )
    a_subject = models.ForeignKey(
        Subject, on_delete=models.CASCADE, related_name="grades", null=True, blank=True
    )
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, related_name="grades", null=True, blank=True
    )

    def __str__(self):
        return f"{self.student} - {self.a_subject} - {self.grade}"
