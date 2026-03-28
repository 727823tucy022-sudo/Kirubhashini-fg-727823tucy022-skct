# Name: Kirubhashini FG
# Roll No: 727823tucy022

import shodan
from datetime import datetime

API_KEY = "bRmgo8V0ppo9guSuBqwOdaRrKGVJ0RJT"

def search_target(query):
    api = shodan.Shodan(API_KEY)
    print(f"\n[+] Searching for: {query}")
    
    try:
        results = api.search(query)
        print(f"[+] Results found: {results['total']}")
        
        for result in results['matches'][:5]:
            print("\nIP:", result['ip_str'])
            print("Port:", result['port'])
            print("Org:", result.get('org', 'N/A'))
            print("Data:", result['data'][:100])
            
    except Exception as e:
        print("Error:", e)

def timestamp():
    print("\nTimestamp:", datetime.now())

if __name__ == "__main__":
    query = input("Enter search query: ")
    timestamp()
    search_target(query)
