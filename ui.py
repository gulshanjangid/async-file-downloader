import tkinter as tk
from tkinter import ttk, messagebox


class DownloaderUI:

    def __init__(self, root):
        self.root = root

        self.root.title("Async File Downloader")
        self.root.geometry("750x550")
        self.root.resizable(False, False)

        self.downloads = []

        self.create_ui()

    # --------------------------------
    # Create UI
    # --------------------------------
    def create_ui(self):

        # Title
        title = tk.Label(
            self.root,
            text="Async File Downloader",
            font=("Arial", 24, "bold")
        )
        title.pack(pady=20)

        # -----------------------------
        # URL
        # -----------------------------
        url_label = tk.Label(
            self.root,
            text="File URL",
            font=("Arial", 12)
        )
        url_label.pack(anchor="w", padx=30)

        self.url_entry = tk.Entry(
            self.root,
            width=80,
            font=("Arial", 11)
        )
        self.url_entry.pack(
            padx=30,
            pady=5
        )

        # -----------------------------
        # File Name
        # -----------------------------
        filename_label = tk.Label(
            self.root,
            text="File Name",
            font=("Arial", 12)
        )
        filename_label.pack(anchor="w", padx=30)

        self.filename_entry = tk.Entry(
            self.root,
            width=80,
            font=("Arial", 11)
        )
        self.filename_entry.pack(
            padx=30,
            pady=5
        )

        # -----------------------------
        # Add Button
        # -----------------------------
        add_button = tk.Button(
            self.root,
            text="Add Download",
            font=("Arial", 11, "bold"),
            command=self.add_download
        )
        add_button.pack(pady=15)

        # -----------------------------
        # Download List
        # -----------------------------
        list_label = tk.Label(
            self.root,
            text="Downloads",
            font=("Arial", 14, "bold")
        )
        list_label.pack(anchor="w", padx=30)

        self.download_frame = tk.Frame(
            self.root,
            bd=1,
            relief="solid"
        )
        self.download_frame.pack(
            padx=30,
            pady=10,
            fill="both"
        )

        # -----------------------------
        # Start Button
        # -----------------------------
        start_button = tk.Button(
            self.root,
            text="Start Downloads",
            font=("Arial", 12, "bold"),
            command=self.start_downloads
        )
        start_button.pack(pady=20)

    # --------------------------------
    # Add Download
    # --------------------------------
    def add_download(self):

        url = self.url_entry.get().strip()
        filename = self.filename_entry.get().strip()

        if not url:
            messagebox.showerror(
                "Error",
                "Please enter a URL"
            )
            return

        if not filename:
            messagebox.showerror(
                "Error",
                "Please enter a file name"
            )
            return

        self.downloads.append(
            {
                "url": url,
                "filename": filename
            }
        )

        self.create_download_row(
            url,
            filename
        )

        self.url_entry.delete(0, tk.END)
        self.filename_entry.delete(0, tk.END)

    # --------------------------------
    # Create Download Row
    # --------------------------------
    def create_download_row(
        self,
        url,
        filename
    ):

        row = tk.Frame(
            self.download_frame
        )

        row.pack(
            fill="x",
            padx=10,
            pady=8
        )

        filename_label = tk.Label(
            row,
            text=filename,
            width=25,
            anchor="w"
        )

        filename_label.pack(
            side="left"
        )

        progress = ttk.Progressbar(
            row,
            length=250,
            mode="determinate"
        )

        progress.pack(
            side="left",
            padx=10
        )

        status = tk.Label(
            row,
            text="Waiting..."
        )

        status.pack(
            side="left"
        )

        # Save references
        self.downloads[-1]["progress"] = progress
        self.downloads[-1]["status"] = status

    # --------------------------------
    # Start Downloads
    # --------------------------------
    def start_downloads(self):

        if not self.downloads:
            messagebox.showwarning(
                "Warning",
                "Please add at least one file"
            )
            return

        messagebox.showinfo(
            "Downloads",
            f"{len(self.downloads)} download(s) ready!"
        )

        # Async downloader will be connected here
        for download in self.downloads:

            download["status"].config(
                text="Ready"
            )


# --------------------------------
# Run Application
# --------------------------------

if __name__ == "__main__":

    root = tk.Tk()

    app = DownloaderUI(root)

    root.mainloop()