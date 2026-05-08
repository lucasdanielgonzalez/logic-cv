from django.urls import path
from . import views

urlpatterns = [
    path('', views.formulario_cv, name='formulario_cv'),
]