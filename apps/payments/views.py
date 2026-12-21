from django.views.generic import TemplateView


class PaymentsIndexView(TemplateView):
    """Placeholder index view for the payments application."""

    template_name = 'payments/index.html'
