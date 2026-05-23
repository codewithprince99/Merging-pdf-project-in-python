import tkinter as tk
from tkinter import filedialog, messagebox
from pypdf import PdfWriter
import os

def merge_pdfs(pdfs, output):
    merger = PdfWriter()
    for pdf in pdfs:
        merger.append(pdf)
    merger.write(output)
    messagebox.showinfo("Success", "PDFs merged successfully!")

def main():
    root = tk.Tk()
    root.title("PDF Merger")
    root.geometry("500x400")

    selected_files = []

    def select_pdfs():
        files = filedialog.askopenfilenames(filetypes=[("PDF files", "*.pdf")])
        if files:
            selected_files.extend(files)
            file_listbox.delete(0, tk.END)
            for file in selected_files:
                file_listbox.insert(tk.END, os.path.basename(file))
            status_label.config(text=f"Selected {len(selected_files)} PDF(s)")

    def merge():
        if not selected_files:
            messagebox.showerror("Error", "Please select PDF files first")
            return
        output_file = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF files", "*.pdf")])
        if output_file:
            try:
                merge_pdfs(selected_files, output_file)
                status_label.config(text="Merge completed!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to merge PDFs: {str(e)}")

    def clear_list():
        selected_files.clear()
        file_listbox.delete(0, tk.END)
        status_label.config(text="No PDFs selected")

    select_button = tk.Button(root, text="Add PDFs", command=select_pdfs)
    select_button.pack(pady=10)

    clear_button = tk.Button(root, text="Clear List", command=clear_list)
    clear_button.pack(pady=5)

    merge_button = tk.Button(root, text="Merge PDFs", command=merge)
    merge_button.pack(pady=10)

    file_listbox = tk.Listbox(root, height=10, width=50)
    file_listbox.pack(pady=10)

    status_label = tk.Label(root, text="No PDFs selected")
    status_label.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
