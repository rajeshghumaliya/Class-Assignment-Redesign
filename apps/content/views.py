from django.views.generic import TemplateView


class HomeView(TemplateView):
    """Render the public homepage for the educational support platform."""

    template_name = 'content/home.html'


class ServicesPlaceholderView(TemplateView):
    """Placeholder view for the public services overview page."""

    template_name = 'content/services.html'


class PricingPlaceholderView(TemplateView):
    """Placeholder view for the public pricing overview page."""

    template_name = 'content/pricing.html'


class AboutPlaceholderView(TemplateView):
    """Placeholder view for the public about page."""

    template_name = 'content/about.html'
