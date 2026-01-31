from django.forms import ModelForm, modelform_factory, DecimalField
from django.forms.widgets import Select
from bboard.models import Bb, Rubric, IceCream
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

class BbForm(ModelForm):
    title = forms.CharField(label={'title':'Название товара'})

    content = forms.CharField(
        label='Описание',
        widget=forms.widgets.Textarea()
    )

    price = forms.DecimalField(
        label='Цена',
        decimal_places=2
    )

    rubric = forms.ModelChoiceField(
        queryset=Rubric.objects.all(),
        label='Рубрика',
        help_text='Вставьте рубрику',
        widget=forms.widgets.Select(attrs={'size': 8})
    )

    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')
        labels = {'title': 'Название товара'}


class IceCreamForm(ModelForm):
    class Meta:
        model = IceCream
        fields = ('flavour', 'description', 'price', 'location')
        labels = {'flavour': 'Вкус'}
        help_texts = {'location': 'Выберите локацию'}
        field_classes = {'price': DecimalField}
        widget=forms.widgets.Select(attrs={'size': 8})
