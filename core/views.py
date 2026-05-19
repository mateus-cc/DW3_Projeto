from django.shortcuts import render, redirect
from core.forms import LoginForm
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from core.models import LinkModel

def login(request):
    if request.user.id is not None:
        return redirect("home")
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            auth_login(request, form.user)
            return redirect("home")
        context = {'acesso_negado': True}
        return render(request, 'login.html', {'form':form})
    return render(request, 'login.html', {'form':LoginForm()})

        
def logout(request):
    if request.method == "POST":
        auth_logout(request)
        return render(request, 'logout.html')
    return redirect("home")


@login_required
def home(request):
    context = {}
    return render(request, 'index.html', context)

@login_required(login_url='login')
def listar_links(request):
    links = LinkModel.objects.all()
    return render(request, 'listar.html', {'links': links})

@login_required(login_url='login')
def cadastrar_link(request):
    if request.method == "POST":
        titulo_digitado = request.POST.get('titulo')
        link_digitado = request.POST.get('link')
        LinkModel.objects.create(titulo=titulo_digitado, link=link_digitado)
        return redirect('listar_links')
    return render(request, 'cadastrar.html')

@login_required(login_url='login')
def editar_link(request, id):
    link_obj = LinkModel.objects.get(id=id)
    
    if request.method == "POST":
        link_obj.titulo = request.POST.get('titulo')
        link_obj.link = request.POST.get('link')
        link_obj.save()
        return redirect('listar_links')
    return render(request, 'editar.html', {'link': link_obj})

@login_required(login_url='login')
def excluir_link(request, id):
    link_obj = LinkModel.objects.get(id=id)
    link_obj.delete()
    return redirect('listar_links')