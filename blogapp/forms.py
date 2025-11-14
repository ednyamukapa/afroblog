from django import forms
from .models import Comments

class CommentsForm(forms.ModelForm):
    class Meta:
        model = Comments
        fields = ('name', 'email', 'body')

        widgets = {
            'name': forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter your name...'
            }),
            'email': forms.EmailInput(attrs={
                'class':'form-control'
            }),
            'body': forms.Textarea(attrs={
                'class':'form-control'
            }),
        }
