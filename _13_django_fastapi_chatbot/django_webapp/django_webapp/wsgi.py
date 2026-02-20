"""
WSGI config for django_webapp project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_webapp.settings')

application = get_wsgi_application() 