from playwright.sync_api import sync_playwright
import time
import os
from selectors import SELECTORS

class WhatsappSender:
    def __init__(self, user_data_dir='whatsapp_data'):
        self.user_data_dir = user_data_dir
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch_persistent_context(
            self.user_data_dir,
            headless=False,
            slow_mo=50
        )
        self.page = self.browser.new_page()

    def login(self):
        self.page.goto("https://web.whatsapp.com")
        # Wait for user to scan QR code if not logged in
        self.page.wait_for_selector(SELECTORS['search_box'], timeout=60000) # 1 minute to login

    def send(self, contact, message_type, text=None, file_path=None, delay=2):
        try:
            # More reliable way to open a chat
            url = f"https://web.whatsapp.com/send?phone={contact}"
            if message_type == 'text' and text:
                # URL-encode text to handle special characters
                from urllib.parse import quote
                url += f"&text={quote(text)}"

            self.page.goto(url)
            self.page.wait_for_selector(SELECTORS['message_input'], timeout=30000)

            if message_type == 'text':
                if text:
                    self.page.press(SELECTORS['message_input'], 'Enter')
            elif message_type in ['image', 'document'] and file_path:
                self.page.click(SELECTORS['attach_button'])

                if message_type == 'image':
                    input_selector = SELECTORS['image_input']
                else: # document
                    input_selector = SELECTORS['document_input']

                with self.page.expect_file_chooser() as fc_info:
                    # Some versions of WA Web show a menu, some don't. This is a bit of a guess.
                    # This assumes clicking attach and then the file type input is the flow.
                    self.page.locator(input_selector).set_input_files(file_path)

                # Wait for the preview and caption box to appear
                self.page.wait_for_selector(SELECTORS['caption_input'], timeout=10000)

                if text: # caption
                    self.page.fill(SELECTORS['caption_input'], text)

                self.page.wait_for_selector(SELECTORS['send_button'], timeout=10000)
                self.page.click(SELECTORS['send_button'])

            time.sleep(delay)
        except Exception as e:
            raise Exception(f"Failed to send message to {contact}: {str(e)}")

    def close(self):
        self.browser.close()
        self.playwright.stop()
