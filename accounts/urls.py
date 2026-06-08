
from django.urls import path,include
from . import views 
app_name = 'accounts'
urlpatterns = [
    path('login/', views.login, name='login'),
    path('register/', views.register, name='register'),
    
    path('google/login/', views.google_login, name='google_login'),
    path('google/callback/', views.google_callback, name='google_callback'),
    path('google/fetch-emails/', views.fetch_emails, name='fetch_emails'),
    
    
]
