from django.views.generic import TemplateView


class EnquiriesIndexView(TemplateView):
    """Placeholder index view for the enquiries application."""

    template_name = 'enquiries/index.html'
