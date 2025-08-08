from rest_framework import serializers
from .models import users_table

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        Model = users_table
        exclude = ['password']
        
