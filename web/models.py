from django.db import models

class Contato(models.Model):
    ASSUNTO_CHOICES = [
        ('pedido_apoio', 'Pedido de Apoio'),
        ('quero_voluntario', 'Quero ser voluntário'),
        ('inscricao_socio', 'Inscrição de Sócio'),
        ('outros', 'Outros'),
    ]

    nome = models.CharField(max_length=100)
    email = models.EmailField()
    assunto = models.CharField(max_length=50, choices=ASSUNTO_CHOICES)
    mensagem = models.TextField()

    def __str__(self):
        return self.nome
