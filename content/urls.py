
from django.urls import path
from . import views
app_name = 'content'
urlpatterns = [
    path('', views.home, name='home'),
    path('content-generator/', views.content_generator, name='content_generator'),
    path('manage-products/', views.manage_products, name='manage_products'),
    path('generate-content/', views.generate_content, name='generate_content'),
    path('content-history/', views.content_history, name='content_history'),
]
