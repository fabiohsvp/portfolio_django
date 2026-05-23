from django.db import models

# Create your models here.
class Habilidade(models.Model):
    nome = models.CharField(max_length=100)
    
    def __str__(self) -> str:
        return self.nome
    
class Projeto(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    tecnologia = models.CharField(max_length=100)
    github = models.URLField(blank=True, null=True)
    
    def __str__(self) -> str:
        return self.titulo