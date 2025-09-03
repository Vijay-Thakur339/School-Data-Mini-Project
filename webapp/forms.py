from django import forms
from .models import School


class SchoolForm(forms.ModelForm):
    class Meta:
        model   = School
        fields  = ['name', 'address', 'city', 'state', 'contact', 'email_id', 'image']

    
    def clean_contact(self):
        contact = self.cleaned_data['contact']
        if not contact.isdigit():
            raise forms.ValidationError("Contact must be numeric")
        return contact
   