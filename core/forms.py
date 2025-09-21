from django import forms
from .models import Profile

class ProfileForm(forms.ModelForm):
    class Meta:
        model=Profile
        fields=['bio','skills_offered','skills_wanted','availability','profile_pic']
        
        