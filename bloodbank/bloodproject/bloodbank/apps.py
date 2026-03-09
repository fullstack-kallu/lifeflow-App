from django.apps import AppConfig


class BloodbankConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'bloodbank'

    def ready(self):
        # Import inside ready() to avoid circular imports
        from .utils import display_network_urls
        display_network_urls()

