from django.urls import path
from .views import attendance_form_view, success_view

urlpatterns = [
    path('form/', attendance_form_view, name='attendance_form'),
    path('success/', success_view, name='attendance_success'),
]
