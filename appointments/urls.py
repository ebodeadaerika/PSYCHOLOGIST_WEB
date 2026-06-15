from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('services/', views.services_list, name='services'),
    path('book/', views.book_appointment, name='book'),
    path('my/', views.my_appointments, name='my_appointments'),
    path('cancel/<int:pk>/', views.cancel_appointment, name='cancel'),
    path('api/slots/', views.available_slots, name='available_slots'),
]
