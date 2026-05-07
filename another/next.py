import requests

def get_joke():
    # This fetches a random programming joke from a free API
    response = requests.get("https://official-joke-api.appspot.com/jokes/programming/random")
    
    if response.status_code == 200:
        joke_data = response.json()[0]
        return f"{joke_data['setup']} \n... {joke_data['punchline']}"
    else:
        return "Couldn't fetch a joke today!"