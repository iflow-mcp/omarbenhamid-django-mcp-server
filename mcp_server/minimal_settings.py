"""
Minimal Django settings for running the MCP server.
"""
SECRET_KEY = 'django-mcp-server-minimal-settings-secret-key'
INSTALLED_APPS = [
    'mcp_server',
]
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}
USE_TZ = True
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'