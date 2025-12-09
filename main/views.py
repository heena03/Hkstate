from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, Client, Contact, Subscriber
from django.shortcuts import render, redirect, get_object_or_404
import random
import os
import uuid
from django.conf import settings

def home(request):
    projects = Project.objects.all()[:6]  # latest 6
    clients = Client.objects.all()[:6]    # latest 6

    if request.method == "POST":
        form_type = request.POST.get("form_type")
        
        if form_type == "contact":
            Contact.objects.create(
                fullname=request.POST.get("fullname"),
                email=request.POST.get("email"),
                mobile=request.POST.get("mobile"),
                city=request.POST.get("city"),
                message=request.POST.get("message")
            )
            messages.success(request, "Message sent successfully!")
            return redirect("/")
        
        elif form_type == "subscribe":
            Subscriber.objects.create(email=request.POST.get("subscribe_email"))
            messages.success(request, "Subscribed successfully!")
            return redirect("/")

    return render(request, "home.html", {
        "projects": projects,
        "clients": clients
    })
# ------------------- HOME (Landing Page) -------------------


    # CONTACT FORM SUBMIT
    if request.method == "POST" and "fullname" in request.POST:
        Contact.objects.create(
            name=request.POST.get("fullname"),
            email=request.POST.get("email"),
            phone=request.POST.get("mobile"),
            city=request.POST.get("city"),
            message=request.POST.get("message")
        )
        messages.success(request, "Message sent successfully!")
        return redirect("/")

    # SUBSCRIBE FORM SUBMIT
    if request.method == "POST" and "subscribe_email" in request.POST:
        Subscriber.objects.create(email=request.POST.get("subscribe_email"))
        messages.success(request, "Subscribed successfully!")
        return redirect("/")

    return render(request, "home.html", {
        "projects": projects,
        "clients": clients
    })


# ------------------- ADMIN PANEL HOME -------------------
def admin_panel(request):
    return render(request, "admin/panel.html")


# ------------------- PROJECTS -------------------

def add_project(request):
    if request.method == "POST":
        name = request.POST.get("name")
        desc = request.POST.get("description")
        image = request.FILES.get("image")

        if not image:
            messages.error(request, "Please upload an image for the project.")
            return redirect("/admin-panel/add-project/")

        # Generate a unique filename
        ext = os.path.splitext(image.name)[1]
        filename = f"{uuid.uuid4().hex}{ext}"
        filepath = os.path.join(settings.MEDIA_ROOT, "projects", filename)

        # Ensure the projects folder exists
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        # Open, resize/crop, and save image
        img = image.open(image)
        img = img.resize((450, 350))  # Resize to 450x350
        img.save(filepath)

        # Save project in database with image path
        Project.objects.create(
            name=name,
            description=desc,
            image=f"projects/{filename}"  # relative to MEDIA_ROOT
        )

        messages.success(request, "Project added successfully!")
        return redirect("/admin-panel/projects/")

    return render(request, "admin/add_project.html")

def list_projects(request):
    projects = Project.objects.all()
    return render(request, 'list_projects.html', {'projects': projects}) 
# ------------------- CLIENTS -------------------
def add_client(request):
    if request.method == "POST":
        name = request.POST.get("name")
        desig = request.POST.get("designation")
        image = request.FILES.get("image")
        Client.objects.create(name=name, designation=desig, image=image)
        messages.success(request, "Client added successfully!")
        return redirect("/admin-panel/clients/")
    return render(request, "admin/add_client.html")

def delete_client(request, client_id):
    # Optional: only allow POST requests for deletion
    if request.method == "POST":
        client = get_object_or_404(Client, id=client_id)
        
        # Delete image file from media folder (optional)
        if client.image:
            client.image.delete(save=False)
        
        client.delete()
        messages.success(request, "Client deleted successfully.")
    return redirect('/')
def list_clients(request):
    data = Client.objects.all()
    return render(request, "admin/clients.html", {"data": data})


# ------------------- CONTACT LIST -------------------
def list_contacts(request):
    data = Contact.objects.all()
    return render(request, "admin/contacts.html", {"data": data})


# ------------------- SUBSCRIBERS LIST -------------------
def list_subscribers(request):
    data = Subscriber.objects.all()
    return render(request, "admin/subscribers.html", {"data": data})
