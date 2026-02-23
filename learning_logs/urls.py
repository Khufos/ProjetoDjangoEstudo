""" 
Esse comentário explica o que o arquivo faz:
- Ele guarda a lista de URLs (urlpatterns).
- Cada URL aponta para uma view.
"""

from django.urls import path, include
# Importa a função 'path' (para criar rotas) e 'include' (para incluir outras configurações de URL).

from . import views
# Importa o arquivo 'views.py' da mesma pasta, para poder usar as funções que você criou lá.

urlpatterns = [
    path('', views.index, name='index'),
    # Quando o usuário acessa a raiz do site (ex: http://localhost:8000/),
    # o Django chama a função 'index' da views.py.
    # O 'name' serve para identificar essa rota em outros lugares do código.

    path('topics/', views.topics, name='topics'),
    # Quando o usuário acessa /topics/, chama a função 'topics' que mostra todos os assuntos.

    path('topics/<topic_id>', views.topic, name='topic'),
    # Quando acessa /topics/algum_id, chama a função 'topic' que mostra um assunto específico.
    # O <topic_id> é um parâmetro que o Django passa para a função.

    path('new_topic', views.new_topic, name='new_topic'),
    # Quando acessa /new_topic, chama a função 'new_topic' que cria um novo assunto.

    path('new_entry/<topic_id>', views.new_entry, name='new_entry'),
    # Quando acessa /new_entry/algum_id, chama a função 'new_entry' para adicionar uma entrada
    # dentro de um assunto específico.

    path('edit_entry/<entry_id>', views.edit_entry, name='edit_entry')
    # Quando acessa /edit_entry/algum_id, chama a função 'edit_entry' para editar uma entrada existente.
]