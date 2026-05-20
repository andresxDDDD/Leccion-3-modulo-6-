from django.shortcuts import render, redirect
from .forms import ContactoForm

def index(request):
    return render(request, "mi_app/index.html")

def contacto(request):
    if request.method == "POST":
        form = ContactoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("contacto_exitoso")
    else:
        form = ContactoForm()
    return render(request, "mi_app/contacto.html", {"form": form})

def contacto_exitoso(request):
    return render(request, "mi_app/contacto_exitoso.html")



def acerca(request):
    return render(request, "mi_app/acerca.html")
