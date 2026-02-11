from django.contrib import admin
from .models import Contato

@admin.register(Contato)
class WebContatoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'email', 'assunto', 'mensagem', )
    search_fields = ('nome', 'email', 'assunto', 'mensagem', )