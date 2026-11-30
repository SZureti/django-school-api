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
