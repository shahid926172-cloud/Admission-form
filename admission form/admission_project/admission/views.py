from django.shortcuts import render, redirect
from .forms import AdmissionForm

def admission_form(request):
    if request.method == 'POST':
        form = AdmissionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('success')
    else:
        form = AdmissionForm()

    return render(request, 'admission_form.html', {'form': form})


def success(request):
    return render(request, 'success.html')