from django.views.generic import TemplateView


class CustomersIndexView(TemplateView):
    """Placeholder index view for the customers application."""

    template_name = 'customers/index.html'
