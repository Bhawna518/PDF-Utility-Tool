import customtkinter as ctk
from tkinter import filedialog, messagebox

from pdf_operations import (
    merge_pdfs,
    extract_pages,
    parse_page_range
)

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")


class PDFUtilityTool(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("PDF Utility Tool")
        self.geometry("900x750")
        self.resizable(False, False)

        self.selected_files = []

        self.create_ui()

    def create_ui(self):

        title = ctk.CTkLabel(
            self,
            text="PDF Utility Tool",
            font=("Arial", 30, "bold")
        )
        title.pack(pady=20)

        # Operation Selection
        operation_frame = ctk.CTkFrame(self)
        operation_frame.pack(fill="x", padx=20, pady=10)

        ctk.CTkLabel(
            operation_frame,
            text="Select Operation",
            font=("Arial", 18, "bold")
        ).pack(pady=10)

        self.operation = ctk.StringVar(value="merge")

        ctk.CTkRadioButton(
            operation_frame,
            text="Merge PDF Files",
            variable=self.operation,
            value="merge"
        ).pack(pady=5)

        ctk.CTkRadioButton(
            operation_frame,
            text="Extract Pages",
            variable=self.operation,
            value="extract"
        ).pack(pady=5)

        # Browse Button
        ctk.CTkButton(
            self,
            text="Browse PDF Files",
            width=220,
            command=self.select_files
        ).pack(pady=15)

        # File Count
        self.file_count_label = ctk.CTkLabel(
            self,
            text="Selected Files: 0"
        )
        self.file_count_label.pack()

        # File Box
        self.file_box = ctk.CTkTextbox(
            self,
            width=750,
            height=180
        )
        self.file_box.pack(pady=10)

        self.file_box.configure(state="disabled")

        # PAGE RANGE SECTION (ALWAYS VISIBLE)
        ctk.CTkLabel(
            self,
            text="Page Numbers / Range (Only for Extract)",
            font=("Arial", 16, "bold")
        ).pack(pady=(15, 5))

        self.page_entry = ctk.CTkEntry(
            self,
            width=400,
            height=35,
            placeholder_text="Examples: 1   |   1-3   |   1,3,5"
        )
        self.page_entry.pack(pady=(0, 20))

        # Buttons
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(pady=15)

        ctk.CTkButton(
            button_frame,
            text="Execute Operation",
            width=180,
            command=self.process_pdf
        ).grid(row=0, column=0, padx=10, pady=10)

        ctk.CTkButton(
            button_frame,
            text="Clear",
            width=120,
            command=self.clear_all
        ).grid(row=0, column=1, padx=10)

        # Status
        self.status_label = ctk.CTkLabel(
            self,
            text="Status: Ready"
        )
        self.status_label.pack(pady=20)

    def select_files(self):

        if self.operation.get() == "merge":

            files = filedialog.askopenfilenames(
                title="Select Multiple PDFs",
                filetypes=[("PDF Files", "*.pdf")]
            )

            self.selected_files = list(files)

        else:

            file = filedialog.askopenfilename(
                title="Select PDF",
                filetypes=[("PDF Files", "*.pdf")]
            )

            if file:
                self.selected_files = [file]

        self.display_files()

    def display_files(self):

        self.file_box.configure(state="normal")
        self.file_box.delete("1.0", "end")

        for file in self.selected_files:
            self.file_box.insert("end", file + "\n")

        self.file_box.configure(state="disabled")

        self.file_count_label.configure(
            text=f"Selected Files: {len(self.selected_files)}"
        )

    def clear_all(self):

        self.selected_files = []

        self.file_box.configure(state="normal")
        self.file_box.delete("1.0", "end")
        self.file_box.configure(state="disabled")

        self.page_entry.delete(0, "end")

        self.file_count_label.configure(
            text="Selected Files: 0"
        )

        self.status_label.configure(
            text="Status: Ready"
        )

    def process_pdf(self):

        try:

            if len(self.selected_files) == 0:
                messagebox.showerror(
                    "Error",
                    "Please select PDF file(s)."
                )
                return

            output_file = filedialog.asksaveasfilename(
                title="Save Output PDF",
                defaultextension=".pdf",
                filetypes=[("PDF Files", "*.pdf")]
            )

            if not output_file:
                return

            # MERGE
            if self.operation.get() == "merge":

                merge_pdfs(
                    self.selected_files,
                    output_file
                )

            # EXTRACT
            else:

                page_text = self.page_entry.get().strip()

                if not page_text:
                    messagebox.showerror(
                        "Error",
                        "Enter page numbers.\n\nExamples:\n1\n1-3\n1,3,5"
                    )
                    return

                pages = parse_page_range(page_text)

                extract_pages(
                    self.selected_files[0],
                    pages,
                    output_file
                )

            self.status_label.configure(
                text="Status: Completed Successfully"
            )

            messagebox.showinfo(
                "Success",
                "Operation Completed Successfully."
            )

        except Exception as e:

            self.status_label.configure(
                text="Status: Failed"
            )

            messagebox.showerror(
                "Error",
                str(e))


if __name__ == "__main__":
    app = PDFUtilityTool()
    app.mainloop()