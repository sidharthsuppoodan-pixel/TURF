from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Turf, Slot, User
from .forms import UserRegistrationForm, SlotForm, TurfForm
from django.db.models import Q

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegistrationForm()
    return render(request, 'booking/register.html', {'form': form})

@login_required
def dashboard(request):
    user = request.user
    if user.role == 'admin':
        turfs = Turf.objects.all()
        slots = Slot.objects.all()
        return render(request, 'booking/admin_dashboard.html', {'turfs': turfs, 'slots': slots})
    elif user.role == 'manager':
        turfs = Turf.objects.filter(manager=user)
        slots = Slot.objects.filter(turf__in=turfs)
        return render(request, 'booking/manager_dashboard.html', {'turfs': turfs, 'slots': slots})
    else: # customer
        turfs = Turf.objects.all()
        available_slots = Slot.objects.filter(is_booked=False)
        my_bookings = Slot.objects.filter(booked_by=user)
        return render(request, 'booking/customer_dashboard.html', {
            'turfs': turfs, 
            'available_slots': available_slots,
            'my_bookings': my_bookings
        })

@login_required
def add_slot(request):
    if request.user.role not in ['admin', 'manager']:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = SlotForm(request.POST)
        if form.is_valid():
            slot = form.save(commit=False)
            # If manager, ensure they only add slots to their turfs
            if request.user.role == 'manager':
                if slot.turf.manager != request.user:
                    return redirect('dashboard')
            slot.save()
            return redirect('dashboard')
    else:
        form = SlotForm()
        # Filter turfs based on role
        if request.user.role == 'manager':
            form.fields['turf'].queryset = Turf.objects.filter(manager=request.user)
    return render(request, 'booking/add_slot.html', {'form': form})

@login_required
def add_turf(request):
    if request.user.role != 'admin':
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = TurfForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = TurfForm()
    return render(request, 'booking/add_turf.html', {'form': form})

@login_required
def book_slot(request, slot_id):
    slot = get_object_or_404(Slot, id=slot_id, is_booked=False)
    slot.is_booked = True
    slot.booked_by = request.user
    slot.save()
    return redirect('dashboard')

@login_required
def cancel_booking(request, slot_id):
    if request.method == 'POST':
        slot = get_object_or_404(Slot, id=slot_id, is_booked=True)
        # Verify permissions: booker, manager, or admin
        is_booker = (slot.booked_by == request.user)
        is_manager = (slot.turf.manager == request.user)
        is_admin = (request.user.role == 'admin')
        
        if is_booker or is_manager or is_admin:
            slot.is_booked = False
            slot.booked_by = None
            slot.save()
    return redirect('dashboard')
