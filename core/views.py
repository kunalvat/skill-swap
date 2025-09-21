from django.shortcuts import render,redirect
from .forms import ProfileForm
from .models import Profile
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


def home(request):
    return render(request,'core/home.html')

def create_profile(request):
    if request.method=='POST':
        form=ProfileForm(request.POST,request.FILES)
        
        if form.is_valid():
            profile=form.save(commit=False)
            profile.user=request.user
            profile.save()
            
            return redirect('match')
        
        else:
            form=ProfileForm()
            
            return render(request,'core/profile.html',{'form':form})
        
        def match(request):
            user_profile=Profile.objects.get(user=request.user)
            matches=Profile.objects.filter(skills_offered__icontains=user_profile.skills_wanted)
            
            return render(request,'core/match.html',{'matches':matches})
        
        
        