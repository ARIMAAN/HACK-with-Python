# Reverse Backdoor (Packless) Assessment Project

This project demonstrates a simple reverse backdoor in Python for educational and assessment purposes.

## Files

- `rev_back.py`: The backdoor client that connects to a listener and executes commands.
- `listener.py`: The server-side listener that receives connections and sends commands.
- `download_execute_reporter.py`: Downloads and executes files, then removes them.
- `hello.txt`: Example file.

## Usage

1. **Install dependencies**:
   ```
   pip install requests
   ```

2. **Start the listener** (on your control machine):
   ```
   python listener.py
   ```

3. **Run the backdoor** (on the target machine):
   ```
   python rev_back.py
   ```

4. **Use the listener** to send commands, upload/download files, or change directories.

## Disclaimer

This code is for educational and assessment use only. Do not use it without proper authorization.

