
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Pet, CareRecord
from .forms import PetForm, CareRecordForm
from functools import wraps
from django.core.exceptions import PermissionDenied

def pet_owner_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'pet_owner':
            raise PermissionDenied
        return view_func(request, *args, **kwargs)

    return wrapper

@login_required
@pet_owner_required
def pet_list(request):
    pets = Pet.objects.filter(owner=request.user)
    return render(request, 'pets/pet_list.html', {'pets': pets})


@login_required
@pet_owner_required
def pet_create(request):
    if request.method == 'POST':
        form = PetForm(request.POST)

        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            pet.save()
            messages.success(request, 'Pet added successfully!')
            return redirect('pet_list')
    else:
        form = PetForm()

    return render(request, 'pets/pet_form.html', {'form': form})


@login_required
@pet_owner_required
def pet_update(request, pk):
    pet = get_object_or_404(Pet, pk=pk, owner=request.user)

    if request.method == 'POST':
        form = PetForm(request.POST, instance=pet)

        if form.is_valid():
            form.save()
            messages.success(request, 'Pet updated successfully!')
            return redirect('pet_list')
    else:
        form = PetForm(instance=pet)

    return render(request, 'pets/pet_form.html', {
        'form': form,
        'pet': pet
    })


@login_required
@pet_owner_required
def pet_delete(request, pk):
    pet = get_object_or_404(Pet, pk=pk, owner=request.user)

    if request.method == 'POST':
        pet.delete()
        messages.success(request, 'Pet deleted successfully!')
        return redirect('pet_list')

    return render(request, 'pets/pet_confirm_delete.html', {'pet': pet})


@login_required
@pet_owner_required
def care_record_list(request, pet_id):
    pet = get_object_or_404(Pet, pk=pet_id, owner=request.user)
    records = pet.care_records.all()

    return render(request, 'pets/care_record_list.html', {
        'pet': pet,
        'records': records,
    })


@login_required
@pet_owner_required
def care_record_create(request, pet_id):
    pet = get_object_or_404(Pet, pk=pet_id, owner=request.user)

    if request.method == 'POST':
        form = CareRecordForm(request.POST)

        if form.is_valid():
            record = form.save(commit=False)
            record.pet = pet
            record.save()
            messages.success(request, 'Care record added successfully!')
            return redirect('care_record_list', pet_id=pet.id)
    else:
        form = CareRecordForm()

    return render(request, 'pets/care_record_form.html', {
        'form': form,
        'pet': pet,
    })


@login_required
@pet_owner_required
def care_record_update(request, pet_id, pk):
    pet = get_object_or_404(Pet, pk=pet_id, owner=request.user)
    record = get_object_or_404(CareRecord, pk=pk, pet=pet)

    if request.method == 'POST':
        form = CareRecordForm(request.POST, instance=record)

        if form.is_valid():
            form.save()
            messages.success(request, 'Care record updated successfully!')
            return redirect('care_record_list', pet_id=pet.id)
    else:
        form = CareRecordForm(instance=record)

    return render(request, 'pets/care_record_form.html', {
        'form': form,
        'pet': pet,
        'record': record,
    })


@login_required
@pet_owner_required
def care_record_delete(request, pet_id, pk):
    pet = get_object_or_404(Pet, pk=pet_id, owner=request.user)
    record = get_object_or_404(CareRecord, pk=pk, pet=pet)

    if request.method == 'POST':
        record.delete()
        messages.success(request, 'Care record deleted successfully!')
        return redirect('care_record_list', pet_id=pet.id)

    return render(request, 'pets/care_record_confirm_delete.html', {
        'pet': pet,
        'record': record,
    })
