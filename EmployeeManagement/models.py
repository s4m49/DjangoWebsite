from django.db import models
import uuid

# Create your models here.

class Tag(models.Model):
    Position = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now_add=True)
    id = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False)

    def __str__(self) -> str:
        return self.Position

class Employee(models.Model):
    EmployeeName = models.CharField(max_length=200)
    EmployeePicture = models.ImageField(default='default.jpg', blank=True, null=True)
    Salary = models.PositiveIntegerField(default=0)
    EmployeeId = models.UUIDField(default=uuid.uuid4, unique=True, primary_key=True, editable=False)
    created = models.DateTimeField(auto_now_add=True)
    tags = models.ManyToManyField(Tag, blank=True)
    Description = models.TextField(max_length=3000, blank=True)

    def __str__(self) -> str:
        return self.EmployeeName

    class Meta:
        ordering = ['-created']
