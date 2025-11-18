from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Event(models.Model):
  title = models.CharField(max_length=150)
  description = models.TextField()
  location = models.CharField(max_length=150)
  date = models.DateField()
  is_active = models.BooleanField(default=True)
  owner = models.ForeignKey(User, on_delete=models.CASCADE)

  def __str__(self):
    return self.title