
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Pet
from .forms import PetForm


@login_required
def pet_list(request):
    pets = Pet.objects.filter(owner=request.user)
    return render(request, 'pets/pet_list.html', {'pets': pets})


@login_required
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

    return render(request, 'pets/pet_form.html', {'form': form, 'pet': pet})


@login_required
def pet_delete(request, pk):
    pet = get_object_or_404(Pet, pk=pk, owner=request.user)

    if request.method == 'POST':
        pet.delete()
        messages.success(request, 'Pet deleted successfully!')
        return redirect('pet_list')

    return render(request, 'pets/pet_confirm_delete.html', {'pet': pet})
