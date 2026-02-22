from rest_framework import viewsets
from .serializers import StudentSerializers
from .models import Student

# Viewsets Define the View Behaviour
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializers