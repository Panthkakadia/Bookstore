from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from books.models import Book
import random

class Command(BaseCommand):
    help = 'Populates the database with sample books'

    def handle(self, *args, **kwargs):
        # Create a test user if it doesn't exist
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={'email': 'test@example.com'}
        )
        if created:
            user.set_password('testpass123')
            user.save()
            self.stdout.write(self.style.SUCCESS('Created test user'))

        # Sample book data
        books_data = [
            {
                'title': 'The Great Gatsby',
                'author': 'F. Scott Fitzgerald',
                'year': 1925,
                'rating': 4.5,
                'description': 'A classic American novel set in the Jazz Age.'
            },
            {
                'title': '1984',
                'author': 'George Orwell',
                'year': 1949,
                'rating': 4.8,
                'description': 'A dystopian social science fiction novel.'
            },
            {
                'title': 'To Kill a Mockingbird',
                'author': 'Harper Lee',
                'year': 1960,
                'rating': 4.7,
                'description': 'A novel about racial injustice in the American South.'
            },
        ]

        for book_data in books_data:
            book, created = Book.objects.get_or_create(
                title=book_data['title'],
                defaults={
                    **book_data,
                    'posted_by': user
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created book: {book.title}')
                )

        self.stdout.write(self.style.SUCCESS('Successfully populated books'))