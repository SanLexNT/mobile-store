from django.shortcuts import render
from .forms import UserLoginForm

# Create your views here.
def login(request):
    form = UserLoginForm
    return render(request, 'users/login.html', {'form': form})

def registration(request):
    return render(request, 'users/registration.html')