from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser

name_validator = RegexValidator(
    regex=r'^[a-zA-Z]+$',
    message="Name must contain only alphabetic characters.")

def validateEmail(value):
    allowed_domains = ['esprit.com', 'univ.tn', 'mit.edu']
    domain = value.split('@')[-1]
    if domain not in allowed_domains:
        raise ValidationError(f"Email domain must be one of the following: {', '.join(allowed_domains)}")

class User(AbstractUser):
    ROLE_CHOICES = [
        ("participant", "Participant"),
        ("committee", "Organizing Committee"),
        ("member", "Member"),
    ]

    
    user_id=models.CharField(max_length=50, unique=True, primary_key=True)
    first_name=models.CharField(max_length=30, validators=[name_validator])
    last_name=models.CharField(max_length=30, validators=[name_validator])
    email=models.EmailField(unique=True)
    role=models.CharField(max_length=20, choices=ROLE_CHOICES)
    nationality=models.CharField(max_length=50)


    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)