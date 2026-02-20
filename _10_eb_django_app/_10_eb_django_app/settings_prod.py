from .settings import *
import os

# 배포/운영에서는 DEBUG모드를 반드시 비활성화 해야 한다.
# DEBUG = False

ALLOWED_HOST = os.getenv('ALLOWED_HOST', '127.0.0.1')
ALLOWED_HOSTS = [ALLOWED_HOST, ]

# 배포 DB 설정
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}