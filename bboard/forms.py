from xml.dom import VALIDATION_ERR

from django.core import validators
from django.core.exceptions import ValidationError
from django.forms import ModelForm, modelform_factory, DecimalField
from django.forms.widgets import Select
from bboard.models import Bb, Rubric
from django import forms

# class BbForm(ModelForm):
#     class Meta:
#         model = Bb
#         fields = ('title', 'content', 'price', 'rubric')


# BbForm = modelform_factory(
#     Bb,
#     fields=('title', 'content', 'price', 'rubric'),
#     labels={'title':'Название товара'},
#     help_texts={'rubric':'Выберите рубрику'},
#     field_classes={'price': DecimalField},
#     widgets={'rubric': Select(attrs={'size': 8})},
# )

# class BbForm(ModelForm):
#     class Meta:
#         model = Bb
#         fields = ('title', 'content', 'price', 'rubric')
#         labels = {'title': 'Название товара'}
#         help_texts = {'rubric': 'Выберите рубрику'}
#         field_classes = {'price': DecimalField}
#         widgets = {'rubric': Select(attrs={'size': 8})}

# class BbForm(ModelForm):
#     title = forms.CharField(label={'title':'Название товара'})
#
#     content = forms.CharField(
#         label='Описание',
#         widget=forms.widgets.Textarea()
#     )
#
#     price = forms.DecimalField(
#         label='Цена',
#         decimal_places=2
#     )
#
#     rubric = forms.ModelChoiceField(
#         queryset=Rubric.objects.all(),
#         label='Рубрика',
#         help_text='Вставьте рубрику',
#         widget=forms.widgets.Select(attrs={'size': 8})
#     )
#
#     class Meta:
#         model = Bb
#         fields = ('title', 'content', 'price', 'rubric')
#         labels = {'title': 'Название товара'}


class BbForm(ModelForm):
    title = forms.CharField(
        label='Название товара',
        validators=[validators.RegexValidator(regex='^.{4,}$')],
        error_messages={'invalid': 'слишком короткое название товара'}
    )

    price = forms.DecimalField(
        label='Цена',
        decimal_places=2
    )
    rubric = forms.ModelChoiceField(
        queryset=Rubric.objects.all(),
        label='Рубрика',
        help_text='Не забудьте выбрать рубрику!',
        widget=forms.widgets.Select(attrs={'size': 8})
    )

    def clean_title(self):
        val = self.cleaned_data['title']
        if val == 'Прошлогодний снег':
            raise ValidationError('К продаже не допускается лол')
        return val

    def clean(self):
        super().clean()
        errors={}
        if not self.cleaned_data['content']:
            errors['content'] = ValidationError('Укажите описание продаваемого товара')

        if self.cleaned_data['price'] < 0:
            errors['price'] = ValidationError('Укажите неотрицательное значение цены')

        if errors:
            raise ValidationError(errors)

    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')
        labels = {'title': 'Название товара'}
