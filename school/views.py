from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Student, Classroom
from .forms import ClassroomForm, StudentForm
from accounts.models import User

# --- Vues pour les Classes ---

@login_required
def classroom_list(request):
    classrooms = Classroom.objects.all()
    return render(request, 'school/classroom_list.html', {'classrooms': classrooms})

@login_required
def classroom_create(request):
    if request.method == 'POST':
        form = ClassroomForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "La classe a été créée avec succès.")
            return redirect('classroom_list')
    else:
        form = ClassroomForm()
    return render(request, 'school/classroom_form.html', {'form': form, 'title': 'Créer une classe'})

@login_required
def classroom_update(request, pk):
    classroom = get_object_or_404(Classroom, pk=pk)
    if request.method == 'POST':
        form = ClassroomForm(request.POST, instance=classroom)
        if form.is_valid():
            form.save()
            messages.success(request, "La classe a été modifiée avec succès.")
            return redirect('classroom_list')
    else:
        form = ClassroomForm(instance=classroom)
    return render(request, 'school/classroom_form.html', {'form': form, 'title': 'Modifier la classe'})

@login_required
def classroom_delete(request, pk):
    classroom = get_object_or_404(Classroom, pk=pk)
    if request.method == 'POST':
        classroom.delete()
        messages.success(request, "La classe a été supprimée.")
        return redirect('classroom_list')
    return render(request, 'school/classroom_confirm_delete.html', {'classroom': classroom})

# --- Vues pour les Élèves (Inscriptions) ---

@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, 'school/student_list.html', {'students': students})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'school/student_detail.html', {'student': student})

@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            # Création de l'utilisateur
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password'] or 'pass123',
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                role='STUDENT'
            )
            # Création du profil élève
            student = form.save(commit=False)
            student.user = user
            student.save()
            messages.success(request, "L'élève a été inscrit avec succès.")
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'school/student_form.html', {'form': form, 'title': 'Inscrire un élève'})

@login_required
def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            # Mise à jour de l'utilisateur
            user = student.user
            user.username = form.cleaned_data['username']
            user.email = form.cleaned_data['email']
            user.first_name = form.cleaned_data['first_name']
            user.last_name = form.cleaned_data['last_name']
            if form.cleaned_data['password']:
                user.set_password(form.cleaned_data['password'])
            user.save()
            # Mise à jour du profil élève
            form.save()
            messages.success(request, "Le dossier de l'élève a été mis à jour.")
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'school/student_form.html', {'form': form, 'title': 'Modifier l\'élève'})

@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        user = student.user
        student.delete()
        user.delete()
        messages.success(request, "L'élève a été supprimé.")
        return redirect('student_list')
    return render(request, 'school/student_confirm_delete.html', {'student': student})
