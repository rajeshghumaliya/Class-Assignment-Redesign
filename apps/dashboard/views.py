from django.views.generic import TemplateView


class DashboardIndexView(TemplateView):
    """Placeholder index view for the administrative dashboard application."""

    template_name = 'dashboard/index.html'
