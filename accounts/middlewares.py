from django.utils.deprecation import MiddlewareMixin
from django.shortcuts import redirect

class ForceLoginOnBackMiddleware(MiddlewareMixin):
    def process_request(self, request):
        if not request.user.is_authenticated:
            return redirect('login')