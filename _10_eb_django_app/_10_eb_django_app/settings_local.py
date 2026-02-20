from .settings import *

DEBUG = True

ALLOWED_HOSTS = []

# 개발 DB 설정
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}