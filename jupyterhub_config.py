import os
import subprocess

c = get_config()  # noqa: F821

c.JupyterHub.ip = '0.0.0.0'
c.JupyterHub.port = 8000
c.JupyterHub.hub_ip = '0.0.0.0'
c.JupyterHub.hub_connect_ip = '127.0.0.1'

c.JupyterHub.db_url = 'sqlite:////srv/jupyterhub/data/jupyterhub.sqlite'

cookie_secret = os.environ.get('JUPYTERHUB_COOKIE_SECRET', '')
if cookie_secret:
    c.JupyterHub.cookie_secret = bytes.fromhex(cookie_secret)

proxy_auth_token = os.environ.get('JUPYTERHUB_PROXY_AUTH_TOKEN', '')
if proxy_auth_token:
    c.ConfigurableHTTPProxy.auth_token = proxy_auth_token

c.JupyterHub.authenticator_class = 'dummy'
admin_password = os.environ.get('JUPYTERHUB_ADMIN_PASSWORD', 'admin')
c.DummyAuthenticator.password = admin_password

admin_user = os.environ.get('JUPYTERHUB_ADMIN_USER', 'admin')
c.Authenticator.admin_users = {admin_user}
c.JupyterHub.admin_access = True

c.JupyterHub.spawner_class = 'simple'
c.Spawner.default_url = '/lab'

c.Spawner.args = ['--allow-root']

c.Spawner.start_timeout = 300
c.Spawner.http_timeout = 120

def pre_spawn_hook(spawner):
    username = spawner.user.name
    try:
        subprocess.check_call(['id', username])
    except subprocess.CalledProcessError:
        subprocess.check_call([
            'useradd', '-m', '-s', '/bin/bash',
            '-d', f'/home/{username}', username
        ])

c.Spawner.pre_spawn_hook = pre_spawn_hook

c.Spawner.environment = {}

c.JupyterHub.log_level = 'DEBUG'
c.Spawner.debug = True