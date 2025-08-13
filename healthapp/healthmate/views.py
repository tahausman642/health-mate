from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
#from .filters import *

# Create your views here.
def register(request):
    if request.method == 'POST':
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        username=request.POST.get('username')
        password=request.POST.get('password')
        confirm_password=request.POST.get('password2')
        email=request.POST.get('email')

        user =User.objects.filter(username=username)
        if user.exists():
            messages.error(request, "Username already exists.")
            return redirect("/register/")
        if password==confirm_password:
            user = User.objects.create(
                username=username,
                first_name=first_name,
                last_name=last_name,
                email=email
            )
            user.set_password(password)
            user.save()
            messages.success(request, "Account creation successful.")
            return redirect("/login_page/")
        else:
            messages.error(request, "Passwords dont match")
            return redirect("/register/")

    return render(request,'register.html')

def login_page(request):
    if request.method == 'POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        if not User.objects.filter(username=username).exists():
            messages.error(request, "Invalid username.")
            return redirect("/login_page/")
        
        user = authenticate(username=username,password=password)

        if user is None:
            messages.error(request, "Invalid password.")
            return redirect("/login_page/")
        else:
            login(request, user)
            return redirect("/dashboard/")
    return render(request, 'login_page.html')

def logout_page(request):
    logout(request)
    return redirect('login_page') 

def User_details(request):
    details = UserProfile.objects.get(user = request.user)
    return render(request,"user_details.html",{"details":details})

def edit_user_details(request):
    if request.method == 'POST':
        user  = request.user
        age = request.POST.get('age')
        gender = request.POST.get('gender')
        height_cm = request.POST.get('height_cm')
        weight_kg = request.POST.get('weight_kg')
        role = request.POST.get('role')

        if UserProfile.objects.filter(user=user).exists():
            details = UserProfile.objects.get(user=user)
            details.age = age
            details.gender = gender
            details.weight_kg = weight_kg
            details.height_cm = height_cm
            details.save()
        else:
            profile = UserProfile.objects.create(
                user = user, 
                age = age, 
                gender = gender, 
                height_cm = height_cm, 
                weight_kg = weight_kg,)
            redirect("user_details")

    return render(request,'edit_user_details.html')

def Profile(request):
    user = request.user
    userProfile = UserProfile.objects.filter(user = user)
    if userProfile is None:
        return render(request,"user_details.html",{"userProfile": userProfile})
    else:
        health_logs = HealthLog.objects.filter(user = user)
        mood_logs = MoodLog.objects.filter(user=user)
        meal_logs = MealLog.objects.filter(user=user)
        return render(request,"user_profile.html",{'health_logs': health_logs,'mood_logs':mood_logs,'meal_logs':meal_logs})   

def dashboard_view(request):
    return render(request, "dashboard.html")


def health_log_view(request):
    if request.method == "POST":
        weight = request.POST.get("weight")
        calories = request.POST.get("calories")
        water = request.POST.get("water")
        HealthLog.objects.create(
            user = request.user,
            weight = weight,
            calories =  calories,
            water = water )
        messages.success(request, "Health log saved!")
        return redirect("dashboard")
    return render(request, "health_log.html")


def mood_log_view(request):
    if request.method == "POST":
        mood = request.POST.get("mood")
        note = request.POST.get("notes")
        MoodLog.objects.create(
            user = request.user,
            mood = mood,
            note = note
        )
        messages.success(request, "Mood log saved!")
        return redirect("dashboard")
    return render(request, "mood_log.html")


def meal_log_view(request):
    if request.method == "POST":
        meal_type = request.POST.get("meal_type")
        description = request.POST.get("description")
        calories = request.POST.get("calories")
        MealLog.objects.create(
            user= request.user,
            meal_type= meal_type,
            calories = calories,
            note = description
        )
        messages.success(request, "Meal log saved!")
        return redirect("dashboard")
    return render(request, "meal_log.html")


def report_view(request):
    user = request.user
    profile = UserProfile.objects.get(user=user)
    height_cm = profile.height_cm / 100  # assuming cm
    weight_kg = profile.weight_kg
    bmi = round(weight_kg / (height_cm ** 2), 1)

    if profile.gender.lower() == "male":
        bmr = round(88.362 + (13.397 * weight_kg) + (4.799 * profile.height_cm) - (5.677 * profile.age))
    else:
        bmr = round(447.593 + (9.247 * weight_kg) + (3.098 * profile.height_cm) - (4.330 * profile.age))

    # Example data from logs
    calorie_intake = 2200
    avg_sleep = 6.5
    mood_summary = "Happy"

    return render(request, 'reports.html', {
        'bmi': bmi,
        'bmr': bmr,
        'calorie_intake': calorie_intake,
        'avg_sleep': avg_sleep,
        'mood_summary': mood_summary
    })

