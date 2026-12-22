import json
import re
from pathlib import Path

# Папка cfg всегда создается в корне проекта (на 2 уровня выше src/net/clients.py)
CFG_DIR = Path(__file__).resolve().parents[2] / 'cfg'


def devLog(tag, log):
    print(f'[client:{tag}] {log}')
    return f'from client: {log}'


def sanitize_filename(name: str) -> str:
    # Убираем символы, запрещенные в именах файлов Windows
    clean = re.sub(r'[\\/*?:"<>|]', '', name).strip()
    return clean or 'default_user'


class Client:
    def __init__(self):
        self.user = []
        self.user_name = ""
        self.user_conf = {}

    def clientAddUserName(self, name):
        clean_name = sanitize_filename(name)
        self.user.append(clean_name)
        self.user_name = clean_name
        devLog('user', f'user name added successfully: {clean_name}')
        return clean_name

    def clientAddUserConf(self, name):
        clean_name = sanitize_filename(name)
        CFG_DIR.mkdir(parents=True, exist_ok=True)
        conf_path = CFG_DIR / f'{clean_name}.json'

        data = {
            "author": clean_name
        }

        with open(conf_path, 'w', encoding='utf-8') as conf:
            json.dump(data, conf, indent=2, ensure_ascii=False)

        self.user_conf = data
        devLog('user', f'user conf added successfully: {conf_path}')
        return conf_path

    def clientLoadUserConf(self, name):
        clean_name = sanitize_filename(name)
        conf_path = CFG_DIR / f'{clean_name}.json'

        if not conf_path.exists():
            devLog('error', f'config not found: {conf_path}')
            return None

        with open(conf_path, 'r', encoding='utf-8') as conf:
            self.user_conf = json.load(conf)

        devLog('user', f'user conf loaded successfully: {clean_name}')
        return self.user_conf
