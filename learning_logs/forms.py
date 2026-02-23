from django import forms
# Importa o módulo 'forms' do Django, usado para criar formulários.

from .models import Topic, Entry
# Importa os modelos Topic e Entry, que serão usados para gerar os formulários automaticamente.


class TopicForm(forms.ModelForm):
    # Cria um formulário baseado no modelo Topic.
    class Meta:
        model = Topic
        # Diz que esse formulário usa o modelo Topic.
        
        fields = ['text']
        # Define quais campos do modelo vão aparecer no formulário (só o campo 'text').
        
        labels = {'text': ''}
        # Define o rótulo (label) do campo 'text'. Aqui está vazio, ou seja, não mostra texto antes do campo.


class EntryForm(forms.ModelForm):
    # Cria um formulário baseado no modelo Entry.
    class Meta:
        model = Entry
        # Diz que esse formulário usa o modelo Entry.
        
        fields = ['text']
        # Define que só o campo 'text' vai aparecer no formulário.
        
        labels = {'text': ''}
        # Remove o rótulo do campo 'text'.
        
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
        # Define que o campo 'text' será exibido como uma área de texto (textarea),
        # com 80 colunas de largura (ou seja, um campo grande para escrever bastante).