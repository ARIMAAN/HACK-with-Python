#!/usr/bin/env python

import requests

def request(url):  
    try:
        return requests.get("http://" + url, timeout=5)
    except requests.exceptions.ConnectionError as e:
        print(f"[!] Connection error for {url}: {e}")
        return None
    except requests.exceptions.InvalidURL as e:
        print(f"[!] Invalid URL {url}: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"[!] Request error for {url}: {e}")
        return None

target_url = ""
wordlist_file = "files-and-dirs-wordlist.txt"

discovered = []

try:
    with open(wordlist_file, "r") as wl_file:
        for line in wl_file:
            word = line.strip()
            if not word:
                continue
            test_url = target_url + "/" + word
            response = request(test_url)
            if response and response.status_code == 200:
                discovered.append(test_url)
                print(f"[+] Discovered --> {test_url} (Status: {response.status_code})")
    
    print(f"\n[*] Total discovered: {len(discovered)}")
except FileNotFoundError:
    print(f"[!] Error: Wordlist file '{wordlist_file}' not found")
except Exception as e:
    print(f"[!] Unexpected error: {e}")
