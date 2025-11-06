from .views import Person
from employee_apis.models import Emp
from rest_framework import serializers

class PersonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Person
        fields = ['id', 'name', 'age', 'email']

        # Optional: Add any custom validation or methods here
        def validate_email(self, value):
            if "@" not in value:
                raise serializers.ValidationError("Invalid email address")
            return value
        
class EmpSerializer(serializers.ModelSerializer):
    class Meta:
        model = Emp
        fields = "__all__"