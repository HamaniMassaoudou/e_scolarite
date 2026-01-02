from django.db import models
from django.conf import settings

class Classroom(models.Model):
    name = models.CharField(max_length=50)
    level = models.CharField(max_length=50)
    capacity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.name} ({self.level})"

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)
    coefficient = models.FloatField(default=1.0)

    def __str__(self):
        return self.name

class Student(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='student_profile')
    classroom = models.ForeignKey(Classroom, on_delete=models.SET_NULL, null=True, related_name='students')
    registration_number = models.CharField(max_length=20, unique=True)
    date_of_birth = models.DateField()
    parent = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='children', limit_choices_to={'role': 'PARENT'})

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.registration_number}"

class Teacher(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='teacher_profile')
    subjects = models.ManyToManyField(Subject, related_name='teachers')

    def __str__(self):
        return self.user.get_full_name()
