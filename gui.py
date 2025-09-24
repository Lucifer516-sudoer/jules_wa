import tkinter as tk
from tkinter import filedialog, messagebox
import threading
import csv
from whatsapp_sender import WhatsappSender

class WhatsappSenderGUI:
    def __init__(self, master):
        self.master = master
        master.title("WhatsApp Sender")

        self.message_type = tk.StringVar(value="text")
        self.image_path = tk.StringVar()
        self.doc_path = tk.StringVar()
        self.csv_path = tk.StringVar()
        self.delay = tk.StringVar(value="2")

        # Message Type
        tk.Label(master, text="Message Type:").grid(row=0, column=0, sticky="w")
        tk.Radiobutton(master, text="Text Only", variable=self.message_type, value="text").grid(row=0, column=1, sticky="w")
        tk.Radiobutton(master, text="Image", variable=self.message_type, value="image").grid(row=0, column=2, sticky="w")
        tk.Radiobutton(master, text="Document", variable=self.message_type, value="document").grid(row=0, column=3, sticky="w")

        # Message/Caption
        tk.Label(master, text="Message/Caption:").grid(row=1, column=0, sticky="w")
        self.message_text = tk.Text(master, height=5, width=50)
        self.message_text.grid(row=1, column=1, columnspan=3, sticky="w")

        # File Selection
        tk.Button(master, text="Select Image", command=self.select_image).grid(row=2, column=0, sticky="w")
        self.image_label = tk.Label(master, text="")
        self.image_label.grid(row=2, column=1, columnspan=3, sticky="w")

        tk.Button(master, text="Select Document", command=self.select_document).grid(row=3, column=0, sticky="w")
        self.doc_label = tk.Label(master, text="")
        self.doc_label.grid(row=3, column=1, columnspan=3, sticky="w")

        tk.Button(master, text="Select CSV", command=self.select_csv).grid(row=4, column=0, sticky="w")
        self.csv_label = tk.Label(master, text="")
        self.csv_label.grid(row=4, column=1, columnspan=3, sticky="w")

        # Delay
        tk.Label(master, text="Delay (seconds):").grid(row=5, column=0, sticky="w")
        tk.Entry(master, textvariable=self.delay, width=5).grid(row=5, column=1, sticky="w")

        # Start Button
        self.start_button = tk.Button(master, text="Start Sending", command=self.start_sending_thread)
        self.start_button.grid(row=6, column=1, pady=10)

        # Log
        self.log_text = tk.Text(master, height=10, width=80)
        self.log_text.grid(row=7, column=0, columnspan=4, pady=10)

    def select_image(self):
        path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.gif")])
        if path:
            self.image_path.set(path)
            self.image_label.config(text=path)

    def select_document(self):
        path = filedialog.askopenfilename()
        if path:
            self.doc_path.set(path)
            self.doc_label.config(text=path)

    def select_csv(self):
        path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if path:
            self.csv_path.set(path)
            self.csv_label.config(text=path)

    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)

    def start_sending_thread(self):
        self.start_button.config(state=tk.DISABLED)
        thread = threading.Thread(target=self.start_sending)
        thread.daemon = True
        thread.start()

    def start_sending(self):
        try:
            csv_path = self.csv_path.get()
            if not csv_path:
                messagebox.showerror("Error", "Please select a CSV file.")
                return

            try:
                with open(csv_path, 'r', encoding='utf-8') as f:
                    reader = csv.reader(f)
                    contacts = [row[0] for row in reader if row] # Ignore empty rows
            except Exception as e:
                messagebox.showerror("Error", f"Failed to read CSV file: {e}")
                return

            message_type = self.message_type.get()
            text = self.message_text.get("1.0", tk.END).strip()
            delay = int(self.delay.get())

            file_path = None
            if message_type == 'image':
                file_path = self.image_path.get()
                if not file_path:
                    messagebox.showerror("Error", "Please select an image file for image message type.")
                    return
            elif message_type == 'document':
                file_path = self.doc_path.get()
                if not file_path:
                    messagebox.showerror("Error", "Please select a document file for document message type.")
                    return

            sender = WhatsappSender()
            self.log("Please log in to WhatsApp Web in the browser window...")
            sender.login()
            self.log("Logged in successfully.")

            for i, contact in enumerate(contacts):
                self.log(f"Sending to {contact} ({i+1}/{len(contacts)})...")
                try:
                    sender.send(contact, message_type, text, file_path, delay)
                    self.log(f"  -> Sent successfully to {contact}")
                except Exception as e:
                    self.log(f"  -> Failed to send to {contact}: {e}")

            sender.close()
            self.log("Finished sending all messages.")
            messagebox.showinfo("Success", "Finished sending all messages.")
        finally:
            self.start_button.config(state=tk.NORMAL)
