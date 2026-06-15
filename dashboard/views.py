from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.utils import timezone
from accounts.models import User
from appointments.models import Appointment, Service
from core.models import ContactMessage


def admin_required(view_func):
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_admin_user:
            messages.error(request, 'Access denied. Admin privileges required.')
            return redirect('core:home')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    wrapper.__doc__ = view_func.__doc__
    return wrapper


@admin_required
def dashboard_home(request):
    today = timezone.now().date()
    total_users = User.objects.filter(role='user').count()
    total_appointments = Appointment.objects.count()
    pending_appointments = Appointment.objects.filter(status='pending').count()
    today_appointments = Appointment.objects.filter(date=today).exclude(
        status='cancelled'
    ).count()
    total_revenue = Appointment.objects.filter(
        status='completed'
    ).aggregate(total=Sum('service__price'))['total'] or 0
    unread_messages = ContactMessage.objects.filter(is_read=False).count()

    recent_appointments = Appointment.objects.select_related(
        'user', 'service'
    ).order_by('-created_at')[:10]

    monthly_appointments = (
        Appointment.objects
        .filter(created_at__year=today.year)
        .annotate(month=TruncMonth('created_at'))
        .values('month')
        .annotate(count=Count('id'))
        .order_by('month')
    )

    status_counts = (
        Appointment.objects
        .values('status')
        .annotate(count=Count('id'))
    )

    return render(request, 'dashboard/home.html', {
        'total_users': total_users,
        'total_appointments': total_appointments,
        'pending_appointments': pending_appointments,
        'today_appointments': today_appointments,
        'total_revenue': total_revenue,
        'unread_messages': unread_messages,
        'recent_appointments': recent_appointments,
        'monthly_appointments': list(monthly_appointments),
        'status_counts': list(status_counts),
    })


@admin_required
def manage_appointments(request):
    status_filter = request.GET.get('status', '')
    appointments = Appointment.objects.select_related('user', 'service', 'time_slot')
    if status_filter:
        appointments = appointments.filter(status=status_filter)
    return render(request, 'dashboard/appointments.html', {
        'appointments': appointments,
        'status_filter': status_filter,
    })


@admin_required
def update_appointment_status(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    new_status = request.POST.get('status')
    if new_status in dict(Appointment.STATUS_CHOICES):
        appointment.status = new_status
        appointment.save()
        messages.success(request, f'Appointment status updated to {new_status}.')
    return redirect('dashboard:appointments')


@admin_required
def manage_users(request):
    users = User.objects.all().annotate(
        appointment_count=Count('appointments')
    )
    return render(request, 'dashboard/users.html', {'users': users})


@admin_required
def manage_messages(request):
    contact_messages = ContactMessage.objects.all()
    return render(request, 'dashboard/messages.html', {
        'contact_messages': contact_messages,
    })


@admin_required
def mark_message_read(request, pk):
    msg = get_object_or_404(ContactMessage, pk=pk)
    msg.is_read = True
    msg.save()
    return redirect('dashboard:messages')
