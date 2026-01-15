from django import forms
from .models import Student
import re


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        labels = {
            'name': 'Full Name',
            'university_id': 'University ID',
            'national_id': 'ID Number',
            'mobile': 'Mobile Number',
            'address': 'Address',
            'birth_date': 'Date of Birth',
            'image': 'Student Image',
        }

    def clean_name(self):
        name = self.cleaned_data['name']
        if not re.match(r'^[A-Za-z\s]+$', name):
            raise forms.ValidationError('Name must contain letters only')
        return name

    def clean_university_id(self):
        uid = str(self.cleaned_data['university_id'])
        if not re.match(r'^[12]\d{8}$', uid):
            raise forms.ValidationError('University ID must start with 1 or 2 and be 9 digits')
        return self.cleaned_data['university_id']

    def clean_national_id(self):
        nid = str(self.cleaned_data['national_id'])
        if not re.match(r'^[984]\d{8}$', nid):
            raise forms.ValidationError('ID Number must start with 9, 8, or 4 and be 9 digits')
        return self.cleaned_data['national_id']

    def clean_mobile(self):
        mobile = self.cleaned_data['mobile']
        if not re.match(r'^(059|056)\d{7}$', mobile):
            raise forms.ValidationError('Mobile number must start with 059 or 056 and be 10 digits')
        return mobile

    def clean_image(self):
        image = self.cleaned_data['image']
        if not image.name.lower().endswith(('.jpg', '.png')):
            raise forms.ValidationError('Only JPG or PNG images are allowed')
        return image
