import csv

from django.conf import settings
from django.core.management.base import BaseCommand

from reviews.models import Category, Genre, Title


class Command(BaseCommand):
    help = 'Загружает Category, Genre, Title и связи genre_title из CSV.'

    def handle(self, *args, **options):
        data_dir = settings.BASE_DIR / 'static' / 'data'

        self.import_category(data_dir / 'category.csv')
        self.import_genre(data_dir / 'genre.csv')
        self.import_titles(data_dir / 'titles.csv')
        self.import_genre_title(data_dir / 'genre_title.csv')

        self.stdout.write(self.style.SUCCESS('Данные успешно загружены.'))

    def import_category(self, path):
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            Category.objects.bulk_create(
                Category(id=row['id'], name=row['name'], slug=row['slug'])
                for row in reader
            )

    def import_genre(self, path):
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            Genre.objects.bulk_create(
                Genre(id=row['id'], name=row['name'], slug=row['slug'])
                for row in reader
            )

    def import_titles(self, path):
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            Title.objects.bulk_create(
                Title(
                    id=row['id'],
                    name=row['name'],
                    year=row['year'],
                    category_id=row['category'],
                )
                for row in reader
            )

    def import_genre_title(self, path):
        with open(path, encoding='utf-8') as f:
            reader = csv.DictReader(f)
            through_model = Title.genre.through
            through_model.objects.bulk_create(
                through_model(
                    title_id=row['title_id'], genre_id=row['genre_id']
                )
                for row in reader
            )
