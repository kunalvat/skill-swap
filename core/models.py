from django.contrib.auth.models import User
from django.db import models

class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    bio=models.TextField()
    skills_offered=models.CharField(max_length=255)
    skills_wanted =models.CharField(max_length=255)
    availability=models.CharField(max_length=100)
    profile_pic=models.ImageField(upload_to='media/',null=True,blank=True)
    
    def __str__(self):
        return self.user.username
    
    