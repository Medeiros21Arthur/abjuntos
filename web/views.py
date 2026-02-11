from django.shortcuts import render, redirect
from django.core.mail import send_mail

from .forms import Formulario  # ajuste o nome se for outro
# ou: from .models import Contato (se você não usa forms)

def home(request):
    return render(request, 'home.html')


def reformas(request):
    return render(request, 'reformas.html')


def cesta(request):
    return render(request, 'cesta.html')


def contato(request):
    if request.method == 'POST':
        form = Formulario(request.POST)

        if form.is_valid():
            contato = form.save()

            # Email de confirmação
            send_mail(
                subject='Recebemos a sua mensagem com sucesso!',
                message=f"""
Olá {contato.nome},

Recebemos a sua mensagem com sucesso!
Em breve entraremos em contacto.

Assunto: {contato.assunto}

Mensagem enviada:
{contato.mensagem}

Obrigado 🙌
""",
                from_email=None,  # usa DEFAULT_FROM_EMAIL
                recipient_list=[contato.email],
                fail_silently=False,
            )

            return redirect('contato')  # evita reenvio no F5

    else:
        form = Formulario()

    return render(request, 'contato.html', {'form': form})
