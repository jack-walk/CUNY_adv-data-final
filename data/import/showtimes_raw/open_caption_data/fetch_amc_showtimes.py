import os
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables from .env
load_dotenv()

API_KEY = os.getenv('AMC_API_KEY')
BASE_URL = os.getenv('AMC_BASE_URL')

# AMC theater mappings (theater name -> filename)
AMC_THEATERS = {
    '19th-st-east-6': '19th St. East 6',
    '34th-street-14': '34th Street 14',
    '84th-street-6': '84th Street 6',
    'bay-plaza-cinema-13': 'Bay Plaza Cinema 13',
    'bay-terrace-6': 'Bay Terrace 6',
    'empire-25': 'Empire 25',
    'fresh-meadows-7': 'Fresh Meadows 7',
    'kips-bay-15': 'Kips Bay 15',
    'lincoln-square-13': 'Lincoln Square 13',
    'magic-johnson-harlem-9': 'Magic Johnson Harlem 9',
    'orpheum-7': 'Orpheum 7',
    'staten-island-11': 'Staten Island 11',
    'village-7': 'Village 7',
}

def fetch_showtimes(theater_id, date):
    """
    Fetch showtimes for a specific theater and date
    theater_id: AMC theater ID
    date: date string (YYYY-MM-DD format)
    """
    # TODO: Adjust endpoint and parameters based on AMC API documentation
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    
    params = {
        'theatreId': theater_id,
        'date': date,
    }
    
    try:
        response = requests.get(f'{BASE_URL}showtimes', headers=headers, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data for theater {theater_id} on {date}: {e}")
        return None

def save_showtimes(theater_name, date, data):
    """
    Save showtimes to file in format matching your existing structure
    """
    date_str = date.replace('-', '-')  # Already in correct format
    folder = f"{date_str}/amc/"
    
    # Find matching theater file
    for file_key, theater_display in AMC_THEATERS.items():
        if theater_display.lower() in theater_name.lower():
            filename = f"{folder}{file_key}.txt"
            with open(filename, 'w') as f:
                f.write(format_showtimes(data))
            print(f"Saved to {filename}")
            return
    
    print(f"Theater {theater_name} not found in mappings")

def format_showtimes(data):
    """
    Format API response data into human-readable showtime format
    TODO: Adjust based on actual API response structure
    """
    output = []
    
    # Parse your API response structure here
    # This is a placeholder - adjust based on actual AMC API format
    
    return '\n'.join(output)

if __name__ == '__main__':
    # Example usage
    # fetch_showtimes('theater_id_here', '2026-11-24')
    print("AMC Showtime Fetcher - Ready to use")
    print(f"API Key loaded: {bool(API_KEY)}")
    print(f"Base URL: {BASE_URL}")
