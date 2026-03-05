from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import SymptomEntry, Symptom   # ✅ added Symptom import
from .forms import SymptomEntryForm


@login_required
def symptom_list(request):
    entries = SymptomEntry.objects.filter(
        user=request.user
    ).order_by('-date')

    return render(request, 'journals/symptom_list.html', {
        'entries': entries
    })


@login_required
def symptom_create(request):

    if request.method == 'POST':
        form = SymptomEntryForm(request.POST, request.FILES)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user

            custom_symptom = form.cleaned_data.get('custom_symptom')
            selected_symptom = form.cleaned_data.get('symptom')

            # ✅ If user typed custom symptom
            if custom_symptom:
                symptom_obj, created = Symptom.objects.get_or_create(
                    name=custom_symptom.strip()
                )
                entry.symptom = symptom_obj

            # ✅ If dropdown selected and no custom
            elif selected_symptom:
                entry.symptom = selected_symptom

            entry.save()
            return redirect('symptom_list')

    else:
        form = SymptomEntryForm()

    return render(request, 'journals/symptom_form.html', {
        'form': form
    })


@login_required
def symptom_delete(request, id):
    entry = get_object_or_404(
        SymptomEntry,
        id=id,
        user=request.user
    )
    entry.delete()

    return redirect('symptom_list')
