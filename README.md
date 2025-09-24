# Automated WhatsApp Invitation Sender

This is a desktop application for sending automated WhatsApp messages to a list of contacts from a CSV file. It supports sending text, images, and documents, and provides a simple GUI to configure and control the sending process.

## Features

*   Send messages in bulk to contacts from a CSV file.
*   Supports multiple message modes:
    *   Text Only
    *   Image with optional caption
    *   Document with optional caption
*   GUI for easy configuration of message type, content, and attachments.
*   Uses Playwright for browser automation, interacting with WhatsApp Web.
*   Persistent login session to avoid scanning the QR code on every run.
*   Configurable delay between messages to prevent being flagged by WhatsApp.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository_url>
    cd <repository_directory>
    ```

2.  **Install Python dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

3.  **Install Playwright browsers:**
    This command downloads the necessary browser binaries for Playwright.
    ```bash
    playwright install --with-deps
    ```

## How to Run

1.  **Prepare your contacts CSV file:**
    Create a CSV file with a single column containing the phone numbers of your contacts. Make sure to include the country code, without any '+' or '00' prefix. For example:
    ```csv
    4917612345678
    15551234567
    ```

2.  **Update CSS Selectors (IMPORTANT):**
    WhatsApp Web's structure changes frequently, which can break the automation. The application relies on CSS selectors to find elements on the page. You will likely need to update these selectors for the application to work correctly.

    *   **Open `selectors.py`:** This file contains all the selectors used by the application.
    *   **Find the correct selectors:**
        1.  Open [web.whatsapp.com](https://web.whatsapp.com) in your browser.
        2.  Log in if necessary.
        3.  Open the browser's developer tools (usually by pressing `F12` or `Ctrl+Shift+I`).
        4.  Use the element inspector tool (it usually has an icon of a mouse cursor in a box) to click on the elements you want to interact with (e.g., the message input box, the attach button, the send button).
        5.  In the developer tools, look for a stable attribute for the selected HTML element. Good attributes to use are `data-testid`, `data-icon`, `aria-label`, or a unique and descriptive class name.
        6.  Update the corresponding value in the `SELECTORS` dictionary in `selectors.py`. For example, if you find that the message input box has the attribute `data-testid="conversation-compose-box-input"`, the selector would be `div[data-testid="conversation-compose-box-input"]`.

3.  **Run the application:**
    ```bash
    python main.py
    ```

4.  **First Run (Login):**
    On the first run, a browser window will open and navigate to WhatsApp Web. You will need to scan the QR code with your phone to log in. The application will store your session data in a `whatsapp_data` directory, so you won't need to log in again on subsequent runs.

5.  **Use the GUI:**
    *   **Message Type:** Select whether you want to send a text, image, or document.
    *   **Message/Caption:** Enter the text message or the caption for your file.
    *   **Select Files:** Use the buttons to select the image, document, and CSV files.
    *   **Delay:** Set a delay in seconds between each message. It's recommended to use a delay of at least a few seconds to avoid being flagged by WhatsApp.
    *   **Start Sending:** Click this button to start the sending process. The progress will be shown in the log area.

## Disclaimer

This tool is intended for personal use and should be used responsibly. Automating WhatsApp messaging may be against their terms of service. The developers of this tool are not responsible for any consequences of its use, including but not limited to account suspension or banning. Avoid spamming and respect the privacy of your contacts.
