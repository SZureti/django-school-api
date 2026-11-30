from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Student
from .serializers import StudentAllSerializer


class All_students(APIView):
    def get(self, request):
        students = Student.objects.all().order_by("id")
        serializer = StudentAllSerializer(students, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class A_student(APIView):
    def get(self, request, id):
        a_student = get_object_or_404(Student, id=id)
        serializer = StudentAllSerializer(a_student)
        return Response(serializer.data, status=status.HTTP_200_OK)
