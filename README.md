# Viber Auto Image Sender

A lightweight Python automation script that monitors a local folder (such as a OneDrive sync folder) and prompts you via a topmost Windows dialog whenever a new image arrives, automatically sending it to a chosen Viber contact or group.

## How It Works
1. Continuously watches the specified directory for new image files (`.png`, `.jpg`, `.jpeg`, `.webp`, `.jfif`).
2. Displays a system-modal **Yes / No** confirmation popup above all open windows.
3. Upon confirmation, brings the Viber desktop app to the foreground, searches for the target recipient, copies the image to the Windows clipboard, pastes it, and sends it.

## Setup & Usage

1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Open `main.py` and configure your variables at the top of the file:
   - `FOLDER`: Full path to the folder you want to monitor.
   - `NAME`: Exact name of the Viber contact or group.
   - Update the search result click coordinates (`pyautogui.click(223, 392)`) to match your screen resolution if needed.
3. Make sure the **Viber Desktop** app is running, then start the script:
   ```bash
   python main.py
   ```
