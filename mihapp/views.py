from django.shortcuts import render, redirect
from mihapp.models import Contact
from mihapp.models import Index


# Create your views here.
def index(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        message = request.POST['message']
        query = Index (name=name, email=email, subject=subject, message=message)
        query.save()
        return redirect("/")

    return render(request, 'index.html')
def about(request):
    return render(request, 'about.html')
def contact(request):
    if request.method == "POST":
        name = request.POST['name']
        email = request.POST['email']
        subject = request.POST['subject']
        message = request.POST['message']
        query = Contact(name=name, email=email, subject=subject, message=message)
        query.save()
        return redirect("/")
    return render(request, 'contact.html')
def gallery(request):
    return render(request, 'gallery.html')
