from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Student, AcademyDetails, Coach

STYLES = ['Ballet', 'Hip Hop', 'Contemporary', 'Salsa', 'Jazz', 'Tap']

class StudentRegistrationForm(forms.ModelForm):
    gender = forms.ChoiceField(choices=[('', 'Select gender')] + [(x,x) for x in ['Male','Female','Other']])
    age = forms.IntegerField(min_value=1, max_value=120)
    style = forms.ChoiceField(label='Dance style', choices=[('', 'Select dance style')] + [(x,x) for x in STYLES])
    class Meta:
        model = Student
        fields = ['name', 'gender', 'age', 'style', 'date', 'state', 'email']
        labels = {'date': 'Date of registration'}
        widgets = {'date': forms.DateInput(format='%Y-%m-%d', attrs={'type':'date'})}

class AdminLoginForm(AuthenticationForm):
    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        if not user.is_superuser or not user.is_staff:
            raise forms.ValidationError('This account cannot access academy management.', code='not_admin')

class PricingForm(forms.ModelForm):
    class Meta:
        model = AcademyDetails
        fields = ['pricing']
        labels = {'pricing': 'Pricing and current offers'}
        widgets = {'pricing': forms.Textarea(attrs={'rows': 6})}

class ContactForm(forms.ModelForm):
    class Meta:
        model = AcademyDetails
        fields = ['address', 'email', 'phone']

class CoachForm(forms.ModelForm):
    class Meta:
        model = Coach
        fields = ['name', 'phone', 'email']
