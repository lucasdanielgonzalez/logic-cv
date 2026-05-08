from django.shortcuts import render
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa
from .forms import CurriculumForm

def formulario_cv(request):
    form = CurriculumForm()
    if request.method == 'POST':
        form = CurriculumForm(request.POST)
        if form.is_valid():
            cv_data = form.save()
            return generar_pdf(cv_data)
    return render(request, 'generador/formulario.html', {'form': form})

def generar_pdf(cv_data):
    template_path = 'cv_template.html'
    context = {'cv': cv_data}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Mi_CV.pdf"'
    template = get_template(template_path)
    html = template.render(context)
    pisa.CreatePDF(html, dest=response)
    return response