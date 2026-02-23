from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse
from .forms import LoginForm
from django.contrib.auth import authenticate
from django.contrib.auth import login as authLogin
from django.contrib.auth import logout,authenticate
from django.contrib.auth.forms import UserCreationForm


def login(request):  
    error = False
    print('==== ENTROU NA VIEW LOGIN ====')  # Debug
    print('METHOD:', request.method)

    if request.method != 'POST':
        # Se for GET, mostra formulário vazio
        form = LoginForm()
    else:
        # Se for POST, pega os dados enviados
        form = LoginForm(data=request.POST)
        print('FORM É VÁLIDO?', form.is_valid())
        print('FORM ERROS:', form.errors)

        if form.is_valid():
            username = request.POST.get('login')
            password = request.POST.get('senha')

            user = authenticate(request, username=username, password=password)
            # Verifica se existe usuário com esse login e senha

            if user:
                # Se usuário existe → faz login
                authLogin(request, user)
                return HttpResponseRedirect(reverse('index'))
            else:
                # Se não existe → mostra erro
                error = True                 

    context = {'form': form, 'error': error}
    return render(request, 'users/login.html', context)
    # Renderiza a página de login com o formulário e possível mensagem de erro.



def logout_view(request):
    """Faz logout do usuario"""
    logout(request)
    # Encerra a sessão do usuário
    return HttpResponseRedirect(reverse('index'))
    # Redireciona para a página inicial

def register(request):
    """Registrar um novo usuario"""
    if request.method != 'POST':
        # Se for GET → mostra formulário vazio
        form = UserCreationForm()
    else:
        # Se for POST → pega dados enviados
        form = UserCreationForm(data=request.POST)
        if form.is_valid():
            new_user = form.save()
            # Cria o novo usuário no banco

            authenticated_user = authenticate(
                username=new_user.username,
                password=request.POST['password1']
            )
            # Autentica o usuário recém-criado

            authLogin(request, authenticated_user)
            # Faz login automático

            return HttpResponseRedirect(reverse('index'))
            # Redireciona para a página inicial

    context = {'form': form}
    return render(request, 'users/register.html', context)
    # Renderiza a página de registro com o formulário