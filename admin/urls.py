"""
Esse comentário explica que o arquivo guarda as rotas (URLs) do projeto.
Ele mostra exemplos de como usar funções, classes e incluir outras configurações de URL.
"""

from django.contrib import admin
# Importa o módulo de administração do Django (painel admin).

from django.urls import path, include
# Importa 'path' (para criar rotas) e 'include' (para incluir outras configurações de URL).

urlpatterns = [
    path('admin/', admin.site.urls),
    # Quando o usuário acessa /admin/, abre o painel administrativo do Django.

    path('', include('learning_logs.urls')),
    # Quando o usuário acessa a raiz do site (ex: http://localhost:8000/),
    # o Django usa as rotas definidas dentro do arquivo learning_logs/urls.py.

    path('users/', include('users.urls')),
    # Quando o usuário acessa /users/, o Django usa as rotas definidas dentro de users/urls.py.
]