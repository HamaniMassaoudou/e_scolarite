from django.db import models
from school.models import Student, Teacher, Subject, Classroom

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    value = models.FloatField()
    date_recorded = models.DateTimeField(auto_now_add=True)
    term = models.CharField(max_length=20) # e.g., Trimestre 1

    def __str__(self):
        return f"{self.student.user.last_name} - {self.subject.name}: {self.value}"

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=(('PRESENT', 'Présent'), ('ABSENT', 'Absent'), ('LATE', 'En retard')))
    reason = models.TextField(blank=True, null=True)
    is_justified = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.user.last_name} - {self.date} - {self.status}"

class Schedule(models.Model):
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='schedules')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)
    day_of_week = models.IntegerField(choices=((1, 'Lundi'), (2, 'Mardi'), (3, 'Mercredi'), (4, 'Jeudi'), (5, 'Vendredi'), (6, 'Samedi')))
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.classroom.name} - {self.subject.name} ({self.get_day_of_week_display()})"
