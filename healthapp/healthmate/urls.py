from django.contrib import admin
from django.urls import path
from healthmate import views

urlpatterns = [
    path('',views.dashboard_view,name='dashboard'),
    path('dashboard/',views.dashboard_view,name='dashboard'),
    path('health_log/',views.health_log_view,name='health_log'),
    path('mood_log/',views.mood_log_view,name='mood_log'),
    path('meal_log/',views.meal_log_view,name='meal_log'),
    path('reports/',views.report_view,name='reports'),
    path('logout/',views.logout_page,name='logout'),
    path('login_page/',views.login_page,name='login_page'),
    path('register/',views.register,name='register'),
    path('user_details/',views.User_details,name='user_details'),
    path('edit_user_details/',views.edit_user_details,name='edit_user_details'),
    path('profile/',views.Profile,name='user_profile'),
]