from django.contrib import admin
# Importa o módulo 'admin' do Django, que serve para configurar o painel administrativo.

from learning_logs.models import Topic, Entry
# Importa os modelos Topic e Entry que você criou, para poder registrá-los no admin.

admin.site.register(Topic)
# Registra o modelo Topic no painel admin.
# Isso significa que você poderá criar, editar e excluir assuntos diretamente pelo admin.

admin.site.register(Entry)
# Registra o modelo Entry no painel admin.
# Isso permite gerenciar as entradas (detalhes dos assuntos) pelo admin também.

# Register your models here.
# Comentário padrão que o Django coloca para lembrar que é aqui que você registra os modelos.