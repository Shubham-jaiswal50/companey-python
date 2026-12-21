from django.http import HttpResponseForbidden

def check_login(view_func):
    def wrapper(request, *args, **kwargs):
        # 1. Access Check (Before function runs)
        if not request.user.is_authenticated:
            return HttpResponseForbidden("Aap logged in nahi hain! Access Denied.")
        
        # 2. Run original view
        return view_func(request, *args, **kwargs)
        
    return wrapper

# Usage in Django View:
@check_login
def profile_view(request):
    return HttpResponse("Welcome to your profile!")