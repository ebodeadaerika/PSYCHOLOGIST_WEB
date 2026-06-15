from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('appointments/', views.manage_appointments, name='appointments'),
    path('appointments/<int:pk>/status/', views.update_appointment_status,
         name='update_status'),
    path('users/', views.manage_users, name='users'),
    path('messages/', views.manage_messages, name='messages'),
    path('messages/<int:pk>/read/', views.mark_message_read, name='mark_read'),
]
