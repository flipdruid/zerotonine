from django.contrib.auth.views import LoginView, LogoutView

class LoginView(LoginView):
    template_name = 'user_login.html'   # your template path
    redirect_authenticated_user = True  # if user is already logged in, redirect them
    next_page = 'tracker_home'                   # where to redirect after login

class CustomLogoutView(LogoutView):
    next_page = "login"   # overrides LOGOUT_REDIRECT_URL