from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Testimonial, SiteSettings
from .forms import ContactForm
from appointments.models import Service


def home(request):
    services = Service.objects.filter(is_active=True)[:6]
    testimonials = Testimonial.objects.filter(is_active=True)[:6]
    return render(request, 'core/home.html', {
        'services': services,
        'testimonials': testimonials,
    })


def about(request):
    settings_obj = SiteSettings.load()
    return render(request, 'core/about.html', {'settings_obj': settings_obj})


def contact(request):
    settings_obj = SiteSettings.load()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Message sent successfully! We will get back to you soon.')
            return redirect('core:contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {
        'form': form,
        'settings_obj': settings_obj,
    })
