from django.urls import path
from . import views

urlpatterns = [
    path('', views.getgempa, name='getgempa'),
]