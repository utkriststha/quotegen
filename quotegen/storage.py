import datetime
import json
from pathlib import Path


def log(text):
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    log_message = f'{timestamp} - {text}\n'
    log_filename = 'logs/QuoteGen ' + datetime.datetime.now().strftime('%Y-%m-%d') + '.txt'
    Path('logs').mkdir(parents=True, exist_ok=True)
    with open(log_filename, 'a') as log_file:
        log_file.write(log_message)


def save_used_quotes(used_quotes):
    file_path = 'output/used_quotes.json'
    Path('output').mkdir(parents=True, exist_ok=True)
    with open(file_path, 'w') as file:
        json.dump(used_quotes, file, indent=4)


def load_used_quotes():
    file_path = 'output/used_quotes.json'
    try:
        with open(file_path, 'r') as file:
            used_quotes = json.load(file)
    except FileNotFoundError:
        used_quotes = []
    return used_quotes


def load_tiktok_access_token():
    file_path = 'credentials/tiktok_access_token.json'
    try:
        with open(file_path, 'r') as file:
            token = json.load(file)["access_token"]
    except FileNotFoundError:
        token = []
    return token
