from django.shortcuts import render, redirect
from .forms import AttendanceForm

def attendance_form_view(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('attendance_success')
    else:
        form = AttendanceForm()
    return render(request, 'attendance_form.html', {'form': form})


def success_view(request):
    return render(request, 'success.html') 
