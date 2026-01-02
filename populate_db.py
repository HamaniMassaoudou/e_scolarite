import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from accounts.models import User
from school.models import Classroom, Subject, Student, Teacher

def populate():
    # Création des classes
    c1 = Classroom.objects.get_or_create(name='6ème A', level='Collège', capacity=30)[0]
    c2 = Classroom.objects.get_or_create(name='3ème B', level='Collège', capacity=25)[0]

    # Création des matières
    s1 = Subject.objects.get_or_create(name='Mathématiques', code='MATH', coefficient=4)[0]
    s2 = Subject.objects.get_or_create(name='Français', code='FRAN', coefficient=3)[0]

    # Création d'un élève
    u_student, created = User.objects.get_or_create(
        username='eleve1',
        first_name='Jean',
        last_name='Dupont',
        role='STUDENT'
    )
    if created:
        u_student.set_password('pass123')
        u_student.save()
    
    Student.objects.get_or_create(
        user=u_student,
        classroom=c1,
        registration_number='MAT-2025-001',
        date_of_birth=date(2013, 5, 15)
    )

    print("Base de données peuplée avec succès !")

if __name__ == '__main__':
    populate()
