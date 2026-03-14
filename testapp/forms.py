from django import forms
from django.contrib.auth.models import User
from django.core import validators

from bboard.models import get_timestamp_path
from testapp.models import Img, Pdf


class RegisterUserForm(forms.ModelForm):
    password1 = forms.CharField(label='Пароль')
    password2 = forms.CharField(label='Пароль (повтор)')

    class Mets:
        model = User
        fields = ('username', 'email',
                  'password1', 'password2'
                  'first_name', 'last_name')

class ImgForm(forms.ModelForm):
    img = forms.ImageField(
        label='Изображения',
        validators=[
            validators.FileExtensionValidator(
                allowed_extensions=('gif', 'jpg', 'png'))],
        error_messages={
            'invalid_extension': 'Иди нафиг с этим форматом'}
    )

    desc = forms.CharField(
        label='Описание',
        widget=forms.widgets.Textarea()
    )

    class Meta:
        model = Img
        fields = '__all__'


class PdfForm(forms.ModelForm):
    # img = forms.ImageField(
    #     label='Pdf_файлы',
    #     validators=[
    #         validators.FileExtensionValidator(
    #             allowed_extensions=('pdf',))],
    #     error_messages={
    #         'invalid_extension': 'Это не пдф, не туда лезешь'}
    # )

    class Meta:
        model = Pdf
        fields = '__all__'
