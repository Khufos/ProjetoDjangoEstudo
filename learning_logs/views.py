from django.shortcuts import render
# Importa a função 'render', que serve para juntar dados + template HTML e devolver uma página.

from .models import Topic, Entry
# Importa os modelos que você criou (Topic e Entry) para poder usá-los nas views.

from .forms import TopicForm, EntryForm
# Importa os formulários que você criou (para adicionar/editar assuntos e entradas).

from django.http import HttpResponseRedirect
# Importa a função que redireciona o usuário para outra página depois de uma ação.

from django.urls import reverse
# Importa 'reverse', que gera o endereço (URL) de uma view a partir do nome dela.

from django.contrib.auth.decorators import login_required
# Importa o decorador 'login_required', que obriga o usuário a estar logado para acessar certas páginas.


# Create your views here.
def index(request):
    """A view é responsável por trabalhar com as requisições"""
    return render(request, 'learning_logs/index.html')
    # Mostra a página inicial (index.html). Não passa dados extras, só renderiza o template.


@login_required
def topics(request):
    """Mostrar todos os assuntos"""
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    # Busca todos os assuntos no banco de dados, ordenados pela data em que foram criados.
    
    context = {'topics': topics}
    # Cria um dicionário com os dados que serão enviados para o template.
    
    return render(request, 'learning_logs/topics.html', context)
    # Renderiza a página 'topics.html' mostrando todos os assuntos.


@login_required
def topic(request, topic_id):
    """Mostra um único assunto e todas as suas entradas"""
    topic = Topic.objects.get(id=topic_id)
    # Busca no banco o assunto que tem o id passado na URL.
    
    entries = topic.entry_set.order_by('-date_added')
    # Pega todas as entradas ligadas a esse assunto, ordenadas da mais recente para a mais antiga.
    
    context = {'topic': topic, 'entries': entries}
    # Prepara os dados para enviar ao template.
    
    return render(request, 'learning_logs/topic.html', context)
    # Renderiza a página 'topic.html' mostrando o assunto e suas entradas.


@login_required
def new_topic(request):
    """Adiciona um novo assunto"""
    if request.method != 'POST':
        # Se o usuário só abriu a página, mostra um formulário vazio.
        form = TopicForm()
    else:
        # Se o usuário enviou dados (POST), cria o formulário com esses dados.
        form = TopicForm(request.POST)
        if form.is_valid():
            # Se os dados são válidos, salva no banco.
            form.save()
            # Depois de salvar, redireciona para a página de assuntos.
            return HttpResponseRedirect(reverse('topics'))
    
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)
    # Renderiza a página 'new_topic.html' com o formulário (vazio ou com erros).


@login_required
def new_entry(request, topic_id):
    """Acrescenta uma nova entrada para um assunto em particular"""
    topic = Topic.objects.get(id=topic_id)
    # Busca o assunto pelo id.
    
    if request.method != 'POST':
        # Se só abriu a página, mostra formulário vazio.
        form = EntryForm()
    else:
        # Se enviou dados, cria formulário com os dados enviados.
        form = EntryForm(data=request.POST)
        if form.is_valid():
            # Cria a entrada mas ainda não salva no banco.
            new_entry = form.save(commit=False)
            # Liga a entrada ao assunto correto.
            new_entry.topic = topic
            # Agora salva no banco.
            new_entry.save()
            # Redireciona para a página do assunto.
            return HttpResponseRedirect(reverse('topic', args=[topic_id]))
    
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)
    # Renderiza a página 'new_entry.html' com o formulário.


@login_required
def edit_entry(request, entry_id):
    """Editar uma entrada existente"""
    entry = Entry.objects.get(id=entry_id)
    # Busca a entrada pelo id.
    
    topic = entry.topic
    # Pega o assunto ligado a essa entrada.
    
    if request.method != 'POST':
        # Se só abriu a página, mostra formulário já preenchido com os dados atuais.
        form = EntryForm(instance=entry)
    else:
        # Se enviou dados, cria formulário com os dados novos.
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            # Se os dados são válidos, salva a atualização.
            form.save()
            # Redireciona para a página do assunto.
            return HttpResponseRedirect(reverse('topic', args=[topic.id]))
    
    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)
    # Renderiza a página 'edit_entry.html' com o formulário.