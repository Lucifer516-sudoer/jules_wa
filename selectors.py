# NOTE: These selectors are placeholders and will likely need to be updated by inspecting the WhatsApp Web DOM.
# To get these selectors:
# 1. Open web.whatsapp.com in your browser.
# 2. Open the browser's developer tools (usually F12 or Ctrl+Shift+I).
# 3. Use the element inspector to find the elements corresponding to the actions (e.g., the message box, attach button).
# 4. Find a stable attribute like 'data-testid', 'aria-label', or a unique class name.
SELECTORS = {
    'search_box': 'div[data-testid="chat-list-search"]',
    'message_input': 'div[data-testid="conversation-compose-box-input"]',
    'attach_button': 'span[data-icon="attach-menu-plus"]',
    # After clicking attach, a menu appears. These selectors are for the items in that menu.
    'image_input': 'input[accept="image/*,video/mp4,video/3gpp,video/quicktime"]',
    'document_input': 'input[accept="*"]',
    # This is the text input that appears after you have selected a file to upload.
    'caption_input': 'div[data-testid="media-caption-input"]',
    'send_button': 'span[data-icon="send"]',
}
