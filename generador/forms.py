from django import forms
from .models import Curriculum

class CurriculumForm(forms.ModelForm):
    class Meta:
        model = Curriculum
        fields = '__all__'
        
        widgets = {
            'nombre_completo': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'Tu nombre aquí...'
            }),
            'puesto': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'Ej: Analista de Sistemas'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'correo@ejemplo.com'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': '+54 11 ...'
            }),
            'linkedin': forms.URLInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'https://linkedin.com/in/tu-perfil'
            }),
            'github': forms.URLInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'https://github.com/tu-usuario'
            }),
            'localidad': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'Ej: Quilmes, Buenos Aires'
            }),
            'idiomas': forms.TextInput(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'placeholder': 'Ej: Inglés (Técnico),',
                'List': 'idiomas-list'
            }),
            # ----------------------------------------
            'resumen': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'rows': 3
            }),
            'experiencia': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'rows': 4
            }),
            'educacion': forms.Textarea(attrs={
                'class': 'form-control bg-dark text-white border-secondary',
                'rows': 3
            }),
        }