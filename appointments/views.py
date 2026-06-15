from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Service, Appointment, TimeSlot
from .forms import AppointmentForm


def services_list(request):
    services = Service.objects.filter(is_active=True)
    return render(request, 'appointments/services.html', {'services': services})


@login_required
def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            existing = Appointment.objects.filter(
                date=appointment.date,
                time_slot=appointment.time_slot,
            ).exclude(status='cancelled').exists()
            if existing:
                messages.error(request, 'This time slot is already booked for the selected date.')
            else:
                appointment.save()
                messages.success(request, 'Appointment booked successfully! We will confirm shortly.')
                return redirect('appointments:my_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'appointments/book.html', {'form': form})


@login_required
def my_appointments(request):
    appointments = Appointment.objects.filter(user=request.user)
    return render(request, 'appointments/my_appointments.html', {
        'appointments': appointments,
    })


@login_required
def cancel_appointment(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, user=request.user)
    if appointment.status in ('pending', 'confirmed'):
        appointment.status = 'cancelled'
        appointment.save()
        messages.success(request, 'Appointment cancelled.')
    else:
        messages.error(request, 'Cannot cancel this appointment.')
    return redirect('appointments:my_appointments')


def available_slots(request):
    date = request.GET.get('date')
    if not date:
        return JsonResponse({'slots': []})
    import datetime
    try:
        d = datetime.date.fromisoformat(date)
    except ValueError:
        return JsonResponse({'slots': []})
    day_of_week = d.weekday()
    booked = Appointment.objects.filter(
        date=d
    ).exclude(status='cancelled').values_list('time_slot_id', flat=True)
    slots = TimeSlot.objects.filter(
        day_of_week=day_of_week, is_available=True
    ).exclude(id__in=booked)
    return JsonResponse({
        'slots': [{'id': s.id, 'label': str(s)} for s in slots]
    })
