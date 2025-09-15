from .base import * #noqa

from .base import BASE_DIR

prod_env_file = path.join(BASE_DIR, ".envs", ".env.prod")

if path.isfile(prod_env_file):
    load_dotenv(prod_env_file)

DEBUG = getenv("DEBUG", "True") == "True" #default to True

ALLOWED_HOSTS = getenv("DJANGO_ALLOWED_HOSTS", "127.0.0.1").split(",")

CSRF_TRUSTED_ORIGINS = getenv("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",")


DATABASES = {
  "default": {
        "ENGINE": 'django.db.backends.postgresql',
        "NAME": getenv("POSTGRES_DB", "fwadbname"),
        "USER": getenv("POSTGRES_USER", "fwadbuser"),
        "PASSWORD": getenv("POSTGRES_PASSWORD", "fwadbpass"),
        "HOST": getenv("POSTGRES_HOST", "fwadb"),
        "PORT": getenv("POSTGRES_PORT", "5432"),
     }   
}

