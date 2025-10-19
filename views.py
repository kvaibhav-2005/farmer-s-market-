from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Farmer, Crop, Consumer
from django.contrib.auth.decorators import login_required

def register_farmer(request):
    if request.method == 'POST':
        name = request.POST['name']
        location = request.POST['location']
        contact = request.POST['contact']
        proof = request.FILES['proof']
        Farmer.objects.create(name=name, location=location, contact=contact, land_proof=proof)
        return redirect('home')
    return render(request, 'register_farmer.html')

def search_crop(request):
    query = request.GET.get('crop_name', '')
    city = request.GET.get('city', '')
    crops = Crop.objects.all()

    if query:
        crops = crops.filter(crop_name__icontains=query)
    if city:
        crops = crops.filter(location__icontains=city)

    return render(request, 'search_results.html', {'crops': crops})

def register_consumer(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        address = request.POST['address']
        city = request.POST['city']
        pincode = request.POST['pincode']
        contact = request.POST['contact']

        user = User.objects.create_user(username=username, password=password)
        Consumer.objects.create(user=user, address=address, city=city, pincode=pincode, contact=contact)
        login(request, user)
        return redirect('home')

    return render(request, 'register_consumer.html')

def consumer_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('home')
    return render(request, 'login.html')

def unified_home(request):
    # Check if user is authenticated and has 'profile' with 'role'
    if request.user.is_authenticated:
        profile = getattr(request.user, 'profile', None)
        if profile:
            if profile.role == 'farmer':
                return redirect('farmer_dashboard')
            elif profile.role == 'consumer':
                return redirect('consumer_dashboard')
    # If not authenticated or no profile, show the unified home page
    return render(request, 'marketplace/unified_home.html')

def farmer_dashboard(request):
    # You can replace 'farmer_dashboard.html' with your actual dashboard template
    return render(request, 'C:/Users/Vaibhav/farmer_marketplace/templates/marketplace/farmer_dashboard.html')
def consumer_dashboard(request):
    # You can replace 'consumer_dashboard.html' with your actual dashboard template
    return render(request, 'C:/Users/Vaibhav/farmer_marketplace/templates/marketplace/consumer_dashboard.html')
