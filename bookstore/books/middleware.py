from django.shortcuts import render

class ErrorHandlingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_exception(self, request, exception):
        if hasattr(exception, 'status_code'):
            if exception.status_code == 403:
                return render(request, 'errors/403.html', status=403)
            elif exception.status_code == 404:
                return render(request, 'errors/404.html', status=404)
        return None