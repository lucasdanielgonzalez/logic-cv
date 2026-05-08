from django.contrib import admin
from django.urls import path, include # Importante agregar 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('generador.urls')), # Esto conecta tu generador
]