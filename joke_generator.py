"""
Random Joke Generator using External API
This script fetches random jokes from the JokeAPI service
"""

import requests
import json
from typing import Dict, Optional


class JokeGenerator:
    """A class to generate random jokes using external API"""
    
    BASE_URL = "https://official-joke-api.appspot.com"
    
    def __init__(self):
        """Initialize the JokeGenerator"""
        self.session = requests.Session()
    
    def get_random_joke(self) -> Optional[Dict]:
        """
        Fetch a random joke from the API
        
        Returns:
            Dict: A dictionary containing the joke details
            None: If the request fails
        """
        try:
            endpoint = f"{self.BASE_URL}/random_joke"
            response = self.session.get(endpoint, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching joke: {e}")
            return None
    
    def get_joke_by_type(self, joke_type: str) -> Optional[Dict]:
        """
        Fetch a random joke of a specific type
        
        Args:
            joke_type (str): Type of joke ('general', 'knock-knock', 'programming')
        
        Returns:
            Dict: A dictionary containing the joke details
            None: If the request fails
        """
        try:
            endpoint = f"{self.BASE_URL}/jokes/{joke_type}/random"
            response = self.session.get(endpoint, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching {joke_type} joke: {e}")
            return None
    
    def get_multiple_jokes(self, count: int = 5) -> Optional[list]:
        """
        Fetch multiple random jokes
        
        Args:
            count (int): Number of jokes to fetch (default: 5)
        
        Returns:
            list: A list of joke dictionaries
            None: If the request fails
        """
        try:
            endpoint = f"{self.BASE_URL}/jokes/random/{count}"
            response = self.session.get(endpoint, timeout=5)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching jokes: {e}")
            return None
    
    def display_joke(self, joke: Dict) -> None:
        """
        Display a joke in a formatted way
        
        Args:
            joke (Dict): The joke dictionary to display
        """
        if joke:
            print("\n" + "="*50)
            print(f"Type: {joke.get('type', 'N/A')}")
            print(f"Setup: {joke.get('setup', 'N/A')}")
            print(f"Punchline: {joke.get('punchline', 'N/A')}")
            print("="*50 + "\n")
        else:
            print("No joke to display")


def main():
    """Main function to demonstrate the joke generator"""
    
    generator = JokeGenerator()
    
    print("🎭 Random Joke Generator 🎭\n")
    
    # Get and display a single random joke
    print("1. Fetching a random joke...")
    joke = generator.get_random_joke()
    generator.display_joke(joke)
    
    # Get and display a programming joke
    print("2. Fetching a programming joke...")
    prog_joke = generator.get_joke_by_type("programming")
    generator.display_joke(prog_joke)
    
    # Get and display a knock-knock joke
    print("3. Fetching a knock-knock joke...")
    knock_knock = generator.get_joke_by_type("knock-knock")
    generator.display_joke(knock_knock)
    
    # Get and display multiple jokes
    print("4. Fetching 3 random jokes...")
    multiple_jokes = generator.get_multiple_jokes(3)
    if multiple_jokes:
        for i, joke in enumerate(multiple_jokes, 1):
            print(f"\nJoke {i}:")
            generator.display_joke(joke)


if __name__ == "__main__":
    main()
