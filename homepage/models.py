from django.db import models
from django.utils import timezone

# Create your models here.
class Stack(models.Model):
    name= models.CharField(max_length=255)
    def __str__(self):
        return self.name.title()

class Project(models.Model):
    name = models.CharField(max_length=255)
    stack=models.ForeignKey(Stack, on_delete=models.CASCADE)
    deployed=models.BooleanField()
    date_created=models.DateTimeField(default=timezone.now)
    def __str__(self):
        return self.name.title()