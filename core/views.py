from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, "home.html")

def about(request):
    context = {
        "name": "Arnelli Shane A. Delloro",
        "student_id": "2014-02900"
    }
    return render(request, "about.html", context)