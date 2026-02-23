from django.db import models  
# Importa o módulo 'models' do Django, que serve para criar tabelas no banco de dados.

from django.contrib.auth.models import User  
# Importa o modelo 'User' do Django, que representa os usuários cadastrados no sistema.

# Create your models here.
class Topic(models.Model):  
    """Um assunto sobre qual o usuário está aprendendo."""  
    text = models.CharField(max_length=200)  
    # Cria uma coluna chamada 'text' que guarda texto curto (até 200 caracteres).
    
    date_added = models.DateTimeField(auto_now_add=True)  
    # Cria uma coluna que guarda a data/hora em que o registro foi criado automaticamente.
    
    owner = models.ForeignKey(User, on_delete=models.CASCADE)  
    # Cria uma coluna que liga este assunto a um usuário específico.
    # Se o usuário for apagado, o assunto também será apagado (CASCADE).

    def __str__(self):  
        """Devolve uma representação em string do modelo."""  
        return self.text  
        # Quando o Django precisar mostrar esse objeto como texto, ele mostra o conteúdo de 'text'.

class Entry(models.Model):  
    """Algo específico sobre um assunto"""  
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)  
    # Cada entrada está ligada a um 'Topic'. Se o assunto for apagado, a entrada também será apagada.
    
    text = models.TextField()  
    # Cria uma coluna para guardar textos grandes (sem limite definido).
    
    date_added = models.DateTimeField(auto_now_add=True)  
    # Guarda automaticamente a data/hora em que a entrada foi criada.
    
    class meta:  
        verbose_name_plural = 'entries'  
        # Define o nome plural do modelo como 'entries' (usado no painel admin do Django).
    
    def __str__(self):  
        """Devolve uma representação de string do modelo"""  
        return self.text[:50] + '...'  
        # Quando o Django mostrar esse objeto como texto, ele mostra só os primeiros 50 caracteres,
        # seguidos de "..." para indicar que o texto continua.