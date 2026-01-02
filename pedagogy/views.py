from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Grade, Attendance
from .forms import GradeForm, AttendanceForm
from school.models import Student, Classroom

# --- Gestion des Notes ---

@login_required
def grade_list(request):
    grades = Grade.objects.all().order_by('-date_recorded')
    return render(request, 'pedagogy/grade_list.html', {'grades': grades})

@login_required
def grade_create(request):
    if request.method == 'POST':
        form = GradeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "La note a été enregistrée avec succès.")
            return redirect('grade_list')
    else:
        form = GradeForm()
    return render(request, 'pedagogy/grade_form.html', {'form': form, 'title': 'Saisir une note'})

@login_required
def grade_update(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            messages.success(request, "La note a été modifiée.")
            return redirect('grade_list')
    else:
        form = GradeForm(instance=grade)
    return render(request, 'pedagogy/grade_form.html', {'form': form, 'title': 'Modifier la note'})

@login_required
def grade_delete(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == 'POST':
        grade.delete()
        messages.success(request, "La note a été supprimée.")
        return redirect('grade_list')
    return render(request, 'pedagogy/grade_confirm_delete.html', {'grade': grade})

# --- Gestion des Absences ---

@login_required
def attendance_list(request):
    attendances = Attendance.objects.all().order_by('-date')
    return render(request, 'pedagogy/attendance_list.html', {'attendances': attendances})

@login_required
def attendance_create(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "L'absence/retard a été enregistré.")
            return redirect('attendance_list')
    else:
        form = AttendanceForm()
    return render(request, 'pedagogy/attendance_form.html', {'form': form, 'title': 'Saisir une absence/retard'})

@login_required
def attendance_update(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        form = AttendanceForm(request.POST, instance=attendance)
        if form.is_valid():
            form.save()
            messages.success(request, "L'enregistrement a été mis à jour.")
            return redirect('attendance_list')
    else:
        form = AttendanceForm(instance=attendance)
    return render(request, 'pedagogy/attendance_form.html', {'form': form, 'title': 'Modifier l\'absence/retard'})

@login_required
def attendance_delete(request, pk):
    attendance = get_object_or_404(Attendance, pk=pk)
    if request.method == 'POST':
        attendance.delete()
        messages.success(request, "L'enregistrement a été supprimé.")
        return redirect('attendance_list')
    return render(request, 'pedagogy/attendance_confirm_delete.html', {'attendance': attendance})
