#!/usr/bin/env python

import requests
from bs4 import BeautifulSoup
import urllib.parse as urlparse

def request(url):
    try:
        return requests.get(url, timeout=5)
    except requests.exceptions.ConnectionError as e:
        print(f"[!] Error connecting to {url}: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"[!] Request error: {e}")
        return None


target_url = "http://10.0.2.5/mutillidae/index.php?page=dns-lookup.php"
response = request(target_url)

if response is not None:
    parsed_html = BeautifulSoup(response.content, features="html.parser")
    forms_list = parsed_html.findAll("form")
    
    if not forms_list:
        print("[!] No forms found on the page")
    else:
        for idx, form in enumerate(forms_list):
            print(f"\n[*] Processing form {idx + 1}")
            action = form.get("action")
            post_url = urlparse.urljoin(target_url, action)
            method = form.get("method", "get").lower()
            
            print(f"[+] Form URL: {post_url}")
            print(f"[+] Form Method: {method}")

            inputs_list = form.findAll("input") 
            post_data = {}
            for input_field in inputs_list:
                input_name = input_field.get("name")     
                input_type = input_field.get("type", "text")
                input_value = input_field.get("value", "")
                if input_type == "text":
                    input_value = "test"
                if input_name:
                    post_data[input_name] = input_value
            
            try:
                if method == "post":
                    result = requests.post(post_url, data=post_data, timeout=5)
                else:
                    result = requests.get(post_url, params=post_data, timeout=5)
                print(f"[+] Response Status: {result.status_code}")
            except requests.exceptions.RequestException as e:
                print(f"[!] Error submitting form: {e}")
else:
    print("[!] Failed to retrieve the page")
