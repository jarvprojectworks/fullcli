import requests
import webbrowser

class Server:
    def __init__(self):
        self.servers_fast = {
            'tg': 'https://t.me',
            'gh': 'https://github.com'
        }

    def openLink(self, server_name):
        if server_name in self.servers_fast:
            webbrowser.open(self.servers_fast[server_name])
        else:
            print(f'[server] Unknown server: {server_name}')


    def requestLink(self, server_name):
        if server_name.lower() in self.servers_fast:
            self.req = requests.get(self.servers_fast[server_name.lower()])
        else:
            print(f'404')

        return self.req.status_code
    