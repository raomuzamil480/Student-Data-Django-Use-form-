from django.shortcuts import render, redirect, get_object_or_404
from .forms import StudentForm
from .models import Student


def student_list(request):
    query = request.GET.get('q', '')   # default empty string

    if query:
        students = Student.objects.filter(name__icontains=query)
    else:
        students = Student.objects.all()

    return render(request, 'list.html', {
        'students': students,
        'query': query
    })

#view
def view_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    return render(
        request,
        'view.html',
        {'student': student}
    )

# Add 
def add_student(request):
    form = StudentForm()

    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('student_list')

    return render(request, 'form.html', {'form': form})

#Edit
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    form = StudentForm(instance=student)

    if request.method == 'POST':
        form = StudentForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():
            form.save()
            return redirect('student_list')

    return render(request, 'form.html', {'form': form})

#Del
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'delete.html', {'student': student})