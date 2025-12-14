from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from books.models import Book
from .serializers import BookSerializer

@api_view(['GET'])
def getRoutes(request):
    routes = [
        {
            'Endpoint': '/api/',
            'method': 'GET',
            'body': None,
            'description': 'Returns an array of available API endpoints'
        },
        {
            'Endpoint': '/api/books/',
            'method': 'GET',
            'body': None,
            'description': 'Returns an array of all books'
        },
        {
            'Endpoint': '/api/books/<id>/',
            'method': 'GET',
            'body': None,
            'description': 'Returns a single book object by ID'
        },
    ]
    return Response(routes)

@api_view(['GET'])
def getBooks(request):
    try:
        books = Book.objects.all()
        serializer = BookSerializer(books, many=True)
        return Response(serializer.data)
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
def getBook(request, pk):
    try:
        book = Book.objects.get(pk=pk)
        serializer = BookSerializer(book, many=False)
        return Response(serializer.data)
    except Book.DoesNotExist:
        return Response(
            {'error': 'Book not found'},
            status=status.HTTP_404_NOT_FOUND
        )
    except Exception as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )