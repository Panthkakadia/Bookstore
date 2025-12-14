from rest_framework import serializers
from books.models import Book
from django.contrib.auth.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username']


class BookSerializer(serializers.ModelSerializer):
    posted_by = UserSerializer(read_only=True)

    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'year', 'rating',
                  'description', 'posted_by', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']