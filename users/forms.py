# from django.contrib.auth.models import User
# (Comentado) — aqui você poderia usar o modelo User do Django para criar um formulário baseado nele.

from django import forms
# Importa o módulo de formulários do Django.

from django.core.exceptions import ValidationError
# Importa a classe ValidationError, usada para mostrar erros de validação quando os dados não são válidos.


# Exemplo comentado de como seria um formulário baseado no modelo User:
# class LoginForm(forms.ModelForm):
#     class Meta:
#         model = User
#         fields = ['username', 'password']
#         labels = {'username': 'Login', 'password': 'senha'}


class LoginForm(forms.Form):
    # Cria um formulário simples (não ligado a modelo).
    
    login = forms.CharField(max_length=30)
    # Campo de texto para o login (máximo 30 caracteres).
    
    senha = forms.CharField(max_length=30, widget=forms.PasswordInput())
    # Campo de texto para a senha, mas com widget PasswordInput,
    # ou seja, os caracteres digitados aparecem escondidos (••••).


    # Exemplo comentado de como validar mais de um campo:
    # def clean_login(self):
    #     nome = self.cleaned_data['login']
    #     if not nome.isalnum():
    #         raise ValidationError(
    #             'O nome de usuário não pode ter caractere especial.'
    #         )
    #     return nome


    def clean_login(self):
        # Função de validação para o campo 'login'.
        nome = self.cleaned_data['login']
        if not(nome.isalnum()):
            # Se o login tiver caracteres especiais, gera um erro.
            raise ValidationError('O nome de usuario nao pode ter caractere especial')
        return nome
        # Se estiver tudo certo, retorna o valor do login.