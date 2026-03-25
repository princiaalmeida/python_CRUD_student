from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm

def create_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('read')
    return render(request, 'create.html', {'form': form})

def read_students(request):
    students = Student.objects.all()
    return render(request, 'read.html', {'students': students})

def update_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('read')
    return render(request, 'update.html', {'form': form})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('read')
