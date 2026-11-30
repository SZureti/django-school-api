from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Subject
from .serializers import SubjectSerializer


class All_subjects(APIView):
    def get(self, request):
        subjects = Subject.objects.all().order_by("id")
        serializer = SubjectSerializer(subjects, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class A_subject(APIView):
    def get(self, request, subject):
        a_subject = get_object_or_404(Subject, subject_name__iexact=subject)
        serializer = SubjectSerializer(a_subject)
        return Response(serializer.data, status=status.HTTP_200_OK)
