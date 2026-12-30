import requests
from quotegen.storage import save_used_quotes, load_used_quotes


def get_zen_quotes(max_attempts=5):
    used_quotes = load_used_quotes()

    for _ in range(max_attempts):
        api_url = 'https://zenquotes.io/api/random'
        response = requests.get(api_url, timeout=30)
        if response.status_code == requests.codes.ok:
            print(response.text)
            data = response.json()
            # Check if the quote is already used
            if data[0] not in used_quotes:
                used_quotes.append(data[0])
                save_used_quotes(used_quotes)
                return data[0]['q'], data[0]['a'], None
            else:
                print("Quote already exists. Fetching another one...")
        else:
            response.raise_for_status()
            raise RuntimeError("Quote API returned an unexpected response.")

    raise RuntimeError("No unused quote found after maximum attempts.")


def get_random_quote(api_key, max_attempts=5):
    used_quotes = load_used_quotes()

    for _ in range(max_attempts):
        api_url = 'https://api.api-ninjas.com/v1/quotes'
        response = requests.get(api_url, headers={'X-Api-Key': api_key}, timeout=30)
        if response.status_code == requests.codes.ok:
            print(response.text)
            data = response.json()
            # Check if the quote is already used
            if data[0] not in used_quotes:
                used_quotes.append(data[0])
                save_used_quotes(used_quotes)
                return data[0]['quote'], data[0]['author'], data[0]['category']
            else:
                print("Quote already exists. Fetching another one...")
        else:
            response.raise_for_status()
            raise RuntimeError("Quote API returned an unexpected response.")

    raise RuntimeError("No unused quote found after maximum attempts.")
