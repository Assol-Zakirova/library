
from django import forms
list_of_bad_words = ['Assol']
class CreateBookForm(forms.Form):
    name = forms.CharField()
    page = forms.CharField()
    image = forms.ImageField()
    def clean(self):
        data = self.cleaned_data
        name = data.get('name')
        if name in list_of_bad_words:
            raise forms.ValidationError('This word is forbidden ')
        return data
