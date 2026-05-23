from django.core.management.base import BaseCommand
from django.db import transaction

from portfolio.dados import habilidades, projetos
from portfolio.models import Habilidade, Projeto


class Command(BaseCommand):
    help = 'Atualiza habilidades e projetos do portfólio a partir de portfolio.dados.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--replace',
            action='store_true',
            help='Remove habilidades e projetos existentes antes de inserir os dados atuais.',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        if options['replace']:
            Habilidade.objects.all().delete()
            Projeto.objects.all().delete()

        for habilidade in habilidades:
            Habilidade.objects.get_or_create(nome=habilidade['nome'])

        for projeto in projetos:
            Projeto.objects.update_or_create(
                titulo=projeto['titulo'],
                defaults={
                    'descricao': projeto['descricao'],
                    'tecnologia': projeto['tecnologia'],
                    'github': projeto['github'],
                },
            )

        self.stdout.write(self.style.SUCCESS('Portfólio atualizado com sucesso.'))
