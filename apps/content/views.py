from django.views.generic import TemplateView


class HomeView(TemplateView):
    """Render the public homepage for the educational support platform."""

    template_name = 'content/home.html'
