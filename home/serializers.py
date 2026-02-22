from django.contrib.auth.models import User
from .models import Student
from rest_framework import serializers

#Serializers Define the Api Representation
class StudentSerializers(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields ="__all__"
        # fields =['name, email, address']
    