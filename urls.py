from django.urls import path
from . import views

app_name = 'marketplace'  # Optional but recommended for namespacing

urlpatterns = [
    path('', views.search_crop, name='home'),
    path('register/', views.register_farmer, name='register_farmer'),
    path('consumer/register/', views.register_consumer, name='register_consumer'),
    path('consumer/login/', views.consumer_login, name='consumer_login'),
    path('search/', views.search_crop, name='search_crop'),
    path('farmer/dashboard/', views.farmer_dashboard, name='farmer_dashboard'),
    path('consumer/dashboard/', views.consumer_dashboard, name='consumer_dashboard'),
  
]
