from django.shortcuts import render, redirect, get_object_or_404
from .dados import certificados, experiencias, formacoes, perfil
from .models import Habilidade, Projeto
from .forms import ContatoForm
from django.core.mail import EmailMessage
from django.conf import settings
from django.contrib import messages


def home(request):
    if request.method == 'POST':
        form = ContatoForm(request.POST)
        if form.is_valid():
            nome = form.cleaned_data['nome']
            email = form.cleaned_data['email']
            assunto = form.cleaned_data['assunto']
            mensagem = form.cleaned_data['mensagem']
            
            corpo_email = f'Mensagem de {nome} <{email}>: \n\n{mensagem}'
            
            email_obj = EmailMessage(
                subject= assunto,
                body= corpo_email,
                from_email= settings.DEFAULT_FROM_EMAIL,
                to=[settings.DEFAULT_FROM_EMAIL],
                reply_to=[email]
            )
            email_obj.send()
            messages.success(request, "Email enviado com sucesso!")
            return redirect('home')
    else:
        form = ContatoForm()

    habilidades = Habilidade.objects.all().order_by('id')
    # Agrupa experiências por empresa (mantendo ordem).
    grouped = []
    for exp in experiencias:
        if grouped and exp['empresa'] == grouped[-1]['empresa']:
            grouped[-1]['roles'].append({k: v for k, v in exp.items() if k != 'empresa'})
        else:
            grouped.append({
                'empresa': exp['empresa'],
                'roles': [{k: v for k, v in exp.items() if k != 'empresa'}]
            })

    # Para grupos com múltiplos cargos, calcule responsabilidades comuns e específicas
    for grupo in grouped:
        roles = grupo['roles']
        if len(roles) > 1:
            sets = [set(r.get('atividades', [])) for r in roles]
            common = list(set.intersection(*sets)) if sets else []
            grupo['common_atividades'] = common
            for r in roles:
                r['atividades_especificas'] = [a for a in r.get('atividades', []) if a not in common]
        else:
            grupo['common_atividades'] = []
            roles[0]['atividades_especificas'] = roles[0].get('atividades', [])

    context = {
        'certificados': certificados,
        'experiencias_grouped': grouped,
        'form': form,
        'formacoes': formacoes,
        'habilidades': habilidades,
        'perfil': perfil,
    }
    return render(request, 'home.html', context)


def lista_projetos(request):
    projetos = Projeto.objects.all().order_by('id')
    context = {'projetos': projetos}
    return render(request, 'projetos.html', context)


def detalhes_projeto(request, id_projeto):
    projeto = get_object_or_404(Projeto, id=id_projeto)
    context = {'projeto': projeto}
    return render(request, 'detalhes_projeto.html', context)
