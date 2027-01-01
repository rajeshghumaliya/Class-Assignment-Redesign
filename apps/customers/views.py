from django.views.generic import TemplateView


class CustomersIndexView(TemplateView):
    """Placeholder index view for the customers application."""

    template_name = 'customers/index.html'


class CustomerRegisterPlaceholderView(TemplateView):
    """Week 2 placeholder view for the customer registration page."""

    template_name = 'customers/register.html'


class CustomerLoginPlaceholderView(TemplateView):
    """Week 2 placeholder view for the customer login page."""

    template_name = 'customers/login.html'
