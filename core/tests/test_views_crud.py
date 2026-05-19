from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from core.models import LinkModel

class LinkCRUDViewsTest(TestCase):
    def test_listar_links_bloqueado_para_usuario_anonimo(self):
        response = self.client.get(reverse('listar_links'))
        self.assertEqual(response.status_code, 302)
    def test_listar_links_usuario_logado(self):
        usuario = User.objects.create_user(username='teste', password='123')
        self.client.force_login(usuario)
        LinkModel.objects.create(titulo='Site da FATEC', link='https://fatec.edu.br')
        response = self.client.get(reverse('listar_links'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'listar.html')
        self.assertContains(response, 'Site da FATEC')
    def test_cadastrar_link_usuario_logado(self):
        usuario = User.objects.create_user(username='teste2', password='123')
        self.client.force_login(usuario)
        response = self.client.get(reverse('cadastrar_link'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'cadastrar.html')
    def test_cadastrar_link_salva_no_banco(self):
        usuario = User.objects.create_user(username='teste3', password='123')
        self.client.force_login(usuario)
        dados_formulario = {
            'titulo': 'Novo Site',
            'link': 'https://novosite.com.br'
        }
        self.client.post(reverse('cadastrar_link'), data=dados_formulario)
        self.assertEqual(LinkModel.objects.count(), 1)
    def test_editar_link_usuario_logado(self):
        usuario = User.objects.create_user(username='teste_editar', password='123')
        self.client.force_login(usuario)
        link_criado = LinkModel.objects.create(titulo='Site Antigo', link='https://antigo.com')
        response = self.client.get(reverse('editar_link', args=[link_criado.id]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'editar.html')
    def test_editar_link_salva_no_banco(self):
        usuario = User.objects.create_user(username='teste_editar_post', password='123')
        self.client.force_login(usuario)
        link_criado = LinkModel.objects.create(titulo='Site Antigo', link='https://antigo.com')
        dados_atualizados = {
            'titulo': 'Site Novo Atualizado',
            'link': 'https://novo.com'
        }
        self.client.post(reverse('editar_link', args=[link_criado.id]), data=dados_atualizados)
        link_banco = LinkModel.objects.get(id=link_criado.id)
        self.assertEqual(link_banco.titulo, 'Site Novo Atualizado')
    def test_deletar_link_usuario_logado(self):
        usuario = User.objects.create_user(username='teste_deletar', password='123')
        self.client.force_login(usuario)
        link_criado = LinkModel.objects.create(titulo='Site para Deletar', link='https://deletar.com')
        self.assertEqual(LinkModel.objects.count(), 1)
        self.client.get(reverse('excluir_link', args=[link_criado.id]))
        self.assertEqual(LinkModel.objects.count(), 0)