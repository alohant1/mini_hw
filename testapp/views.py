import io
from xml.dom.minidom import Document

from PIL import report
from django.core.files.base import ContentFile
from django.db import transaction
from django.db.transaction import atomic
from django.http import HttpResponse
from django.shortcuts import render, redirect

from testapp.forms import ImgForm, PdfForm
from testapp.models import Img, Pdf


# @transaction.atomic
# def my_view(request):
#     if formset.is_valid():
#         with atomic():
#             # savepoint -> savepoint_commit
#             pass

def add_img(request):
    if request.method == 'POST':
        form = ImgForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('testapp:add')
    else:
        form = ImgForm()

    imgs = Img.objects.all()

    context = {'form': form, 'imgs': imgs}
    return render(request, 'testapp/add.html', context)


def add_pdf(request):
    if request.method == 'POST':
        form = PdfForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('testapp:add_pdf')
    else:
        form = PdfForm()

    pdfs = Pdf.objects.all()

    context = {'form': form, 'pdfs': pdfs}
    return render(request, 'testapp/add_pdf.html', context)

def fake_index(request):
    pdfs = Pdf.objects.get(pk=1)
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename={pdfs}'
    # context = {'pdfs': pdfs}
    # return render(request, 'testapp/fake_index.html', context)
    context = {'response': response}
    return render(request, 'testapp/fake_index.html', context)


# def generate_pdf(request):
#     buffer = io.BytesIO()
#     p = canvas.Canvas(buffer)
#     p.drawString(100, 100, "Hello World")
#     p.showPage()
#     p.save()
#
#     pdf_content = ContentFile(buffer.getvalue())
#     doc = Document()
#     doc.pdf_file.save('generated.pdf', pdf_content)
#     doc.save()

