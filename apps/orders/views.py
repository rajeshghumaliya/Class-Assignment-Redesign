from django.views.generic import TemplateView


class OrdersIndexView(TemplateView):
    """Placeholder index view for the orders application."""

    template_name = 'orders/index.html'
