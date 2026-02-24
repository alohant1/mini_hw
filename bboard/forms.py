from django.contrib.auth.models import User
from django.forms import ModelForm
from bboard.models import Bb
from django import forms

class BbForm(ModelForm):
    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')


class SearchForm(forms.Form):
    keyword = forms.CharField(max_length=20, label='Искомое слово')
