from django.urls import path
from .views import admission_form, success

urlpatterns = [
    path('', admission_form, name='admission'),
    path('success/', success, name='success'),
]