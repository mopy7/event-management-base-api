from rest_framework import serializers
from events.models import Event
from django.contrib.auth.models import User

class EventSerializer(serializers.ModelSerializer):
  class Meta:
    model = Event
    fields = '__all__'
    read_only_fields = ['owner']

class RegisterSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ['username', 'email', 'password']

    extra_kwargs = {
      'password': {'write_only': True}
    }
  
  def create(self, validated_data):
    return User.objects.create_user(
      username=validated_data['username'],
      email=validated_data.get('email'),
      password=validated_data['password'] 
    )