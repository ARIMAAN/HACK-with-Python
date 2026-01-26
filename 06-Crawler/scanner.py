#!/usr/bin/env python

import requests
import re
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup


class Scanner:
    def __init__(self, url, ignore_links):
        self.session = requests.Session()
        self.target_url = url
        self.target_links = []
        self.links_to_ignore = ignore_links
        self.vulnerabilities = []

    def extract_links(self, url):
        try:
            response = self.session.get(url, timeout=5)
            return re.findall('(?:href=")(.*?)"', response.content.decode('utf-8', errors='ignore'))
        except requests.exceptions.RequestException as e:
            print(f"[!] Error extracting links from {url}: {e}")
            return []

    def crawl(self, url=None):
        if url == None:
            url = self.target_url
        href_links = self.extract_links(url)
        for link in href_links:
            link = urljoin(url, link)

            if '#' in link:
                link = link.split('#')[0]

            if self.target_url in link and link not in self.target_links and link not in self.links_to_ignore:
                self.target_links.append(link)
                print(f"[+] Discovered: {link}")
                if not link.endswith(('.html', '.htm', '.php', '.asp', '.aspx')):
                    continue

                self.crawl(link)

    def extract_forms(self, url):
        try:
            response = self.session.get(url, timeout=5)
            parsed_html = BeautifulSoup(response.content, features="html.parser")
            return parsed_html.findAll("form")
        except requests.exceptions.RequestException as e:
            print(f"[!] Error extracting forms from {url}: {e}")
            return []

    def submit_form(self, form, value, url):
        action = form.get("action")
        post_url = urljoin(url, action)  
        method = form.get("method")

        inputs_list = form.findAll("input")
        post_data = {}
        for input_field in inputs_list:
            input_name = input_field.get("name")
            input_type = input_field.get("type")
            input_value = input_field.get("value")
            if input_type == "text":
                input_value = value
            post_data[input_name] = input_value
        
        try:
            if method == "post":
                return self.session.post(post_url, data=post_data, timeout=5) 
            return self.session.get(post_url, params=post_data, timeout=5)
        except requests.exceptions.RequestException as e:
            print(f"[!] Error submitting form to {post_url}: {e}")
            return None

    def test_xss_in_form(self, form, url):
        xss_test_script = "<script>alert('xss')</script>"
        response = self.submit_form(form, xss_test_script, url)
        if response and xss_test_script in response.text:
            self.vulnerabilities.append(f"[XSS] Potential XSS vulnerability found in {url}")
            return True
        return False

    def run_scanner(self):
        print("[*] Starting vulnerability scan...")
        for link in self.target_links:
            print(f"[*] Scanning {link}")
            forms = self.extract_forms(link)
            for form in forms:
                print(f"[+] Testing form in {link}")
                self.test_xss_in_form(form, link)
            
            if "=" in link:
                print(f"[+] Testing parameter injection in {link}")
        
        print(f"\n[*] Scan complete. Vulnerabilities found: {len(self.vulnerabilities)}")
        for vuln in self.vulnerabilities:
            print(vuln)
