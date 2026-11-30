from decimal import ROUND_HALF_UP, Decimal

from django.db.models import Avg
from rest_framework import serializers

from .models import Subject


class SubjectSerializer(serializers.ModelSerializer):
    students = serializers.SerializerMethodField()
    grade_average = serializers.SerializerMethodField()

    class Meta:
        model = Subject
        fields = ["subject_name", "professor", "students", "grade_average"]

    def get_students(self, instance):
        return instance.students.count()

    def get_grade_average(self, instance):
        average = instance.grades.aggregate(Avg("grade"))["grade__avg"]
        if average is None:
            return 0
        return float(Decimal(average).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
