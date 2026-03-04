from http.client import HTTPResponse

from django.db.models import Count

from bboard.models import Rubric

def my_middleware(next):
    print('Инициализания')
    # initialisation
    def core_middleware(request):
        print('Обработка запроса')
        # Обработка запроса клиента
        response = next(request)
        # Обработка ответа
        print('Обработка ответа')
        return response
    return core_middleware

class MyMiddleware:
    def __init__(self, next):
        self.next = next
        # initialisation

    def __call__(self, request):
        print('Обработка запроса')
        # Обработка запроса клиента
        response = self.next(request)
        # Обработка ответа
        print('Обработка ответа')
        return response


class RubricMiddleware:
    def __init__(self, get_response):
        self._get_response = get_response


    def __call__(self, request):
        return self._get_response(request)

    def process_template_response(self, request, response):
        response.context_data['rubrics'] = Rubric.objects.annotate(
            cnt=Count('bb')).filter(cnt__gt=0)
        return response


class FirstMiddleware:
    def __init__(self, get_response):
        self._get_response = get_response

    def __call__(self, request):
        print('We are in first middleware, first')
        response = self._get_response(request)
        print('We are in first middleware, second')
        return response


class SecondMiddleware:
    def __init__(self, get_response):
        self._get_response = get_response

    def __call__(self, request):
        print('We are in second middleware, first')
        response = self._get_response(request)
        print('We are in second middleware, second')
        return response

