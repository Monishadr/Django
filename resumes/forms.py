from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = '__all__'
from django import forms
from django.contrib.auth.models import User

class SignUpForm(forms.ModelForm):
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_password2(self):
        password1 = self.cleaned_data.get("password")
        password2 = self.cleaned_data.get("password2")

        if password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        return password2
from django import forms
from .models import Resume

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['name', 'email', 'phone', 'skill1', 'skill2', 'skill3', 'skill4', 'university', 'degree', 'graduation_year', 'job_title', 'company', 'duration', 'responsibilities']
        from django import forms
from django.contrib.auth.models import User

class SignUpForm(forms.ModelForm):
    password2 = forms.CharField(label="Confirm Password", widget=forms.PasswordInput)
    is_staff = forms.BooleanField(required=False, label="Staff Status")

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def clean_password2(self):
        password1 = self.cleaned_data.get("password")
        password2 = self.cleaned_data.get("password2")

        if password1 != password2:
            raise forms.ValidationError("Passwords do not match.")
        return password2

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  # Hash the password
        # Optionally, set the user as staff if the checkbox is checked
        user.is_staff = self.cleaned_data.get('is_staff', False)
        if commit:
            user.save()
        return user
