# Web Vulnerability Scanner & Crawler

A collection of Python tools for web crawling, form extraction, and vulnerability scanning.

## Tools Overview

### 1. **vulnerability_scanner.py**
Automated web crawler that discovers all links on a target website and builds a site map.

**Features:**
- Recursive link discovery
- Automatic encoding detection
- Error handling and timeouts
- Duplicate link prevention

**Usage:**
```bash
python vulnerability_scanner.py
```

**Configuration:**
- Edit `target_url` variable to set the target website
- Modify timeout settings as needed

---

### 2. **scanner.py**
Comprehensive vulnerability scanner that detects XSS and parameter injection vulnerabilities.

**Features:**
- Form discovery and extraction
- Automated XSS testing
- Parameter injection testing
- Detailed vulnerability reporting

**Usage:**
```bash
python scanner.py
```

**Key Methods:**
- `crawl()` - Discovers all links on target
- `extract_forms()` - Extracts all forms from pages
- `test_xss_in_form()` - Tests for XSS vulnerabilities
- `run_scanner()` - Executes full vulnerability scan

---

### 3. **extract_forms.py**
Extracts and tests HTML forms from web pages.

**Features:**
- Form field detection
- Automatic form submission
- Support for GET and POST methods
- Detailed form analysis

**Usage:**
```bash
python extract_forms.py
```

**Configuration:**
- Set `target_url` to the page containing forms
- Forms are automatically extracted and tested with sample data

---

### 4. **post.py**
Automated password brute-force tool for login pages.

**Features:**
- Wordlist-based password testing
- Configurable target URL
- Error handling and timeouts
- Session management

**Usage:**
```bash
python post.py
```

**Configuration:**
- Edit `target_url` for the login page
- Edit `password_file` for the wordlist location
- Modify `data_dict` for target form fields

**Required Files:**
- `passwords.txt` - Wordlist of passwords to test

---

### 5. **crawler.py**
Directory enumeration tool that discovers common directories and files.

**Features:**
- HTTP status code detection
- Wordlist-based enumeration
- Error handling
- Results logging

**Usage:**
```bash
python crawler.py
```

**Configuration:**
- Edit `target_url` to set the target domain
- Edit `wordlist_file` to specify wordlist location
- Currently uses `files-and-dirs-wordlist.txt`

**Required Files:**
- `files-and-dirs-wordlist.txt` - Directory/file wordlist

---

## Wordlists Included

### `subdomains-wordlist.txt`
Common subdomain names for subdomain enumeration.

### `files-and-dirs-wordlist.txt`
Common directory and file names for directory enumeration.

### `passwords.txt`
Sample passwords for brute-force testing (for educational purposes).

---

## Requirements

