from django.shortcuts import render

# Create your views here.
def about(request):
    return render(request, 'about.html')
def academics(request):
    return render(request, 'academics.html')
def admissions(request):
    return render(request, 'admissions.html')
def alumni(request):
    return render(request, 'alumni.html')
def contact(request):
    return render(request, 'contact.html')
