from django.db import models
from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    height_cm = models.FloatField()
    weight_kg = models.FloatField()
    role = models.CharField(max_length=10, choices=[('patient', 'Patient'), ('doctor', 'Doctor')])

class Appointment(models.Model):
    patient = models.ForeignKey(User, related_name='patient_appts', on_delete=models.CASCADE)
    doctor = models.ForeignKey(User, related_name='doctor_appts', on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=10, choices=[('pending', 'Pending'), ('approved', 'Approved')], default='pending')

class HealthLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    weight = models.FloatField()
    water = models.IntegerField()
    calories = models.IntegerField()

class MoodLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    mood = models.CharField(max_length=20,choices=[('happy', 'Happy'), ('calm', 'Calm'), ('tired', 'Tired'), ('sad', 'Sad'), ('stressed', 'Stressed'), ('angry', 'Angry')])
    note = models.TextField(blank=True)

class MealLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    meal_name = models.CharField(max_length=50)
    meal_type = models.CharField(max_length=20)
    calories = models.IntegerField()
    note = models.TextField(blank=True)

