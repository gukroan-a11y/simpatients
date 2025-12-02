from django.shortcuts import render, get_object_or_404, redirect
from .models import Patient
from .forms import PatientForm


def patient_list(request):
    patients = Patient.objects.all().order_by('code')
    return render(request, 'registry/patient_list.html', {'patients': patients})


def patient_detail(request, pk):
    patient = get_object_or_404(Patient, pk=pk)
    visits = patient.visits.all().order_by('-date')
    return render(request, 'registry/patient_detail.html', {
        'patient': patient,
        'visits': visits,
    })


def patient_create(request):
    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("patient_list")
    else:
        form = PatientForm()

    return render(request, "registry/patient_form.html", {"form": form})
