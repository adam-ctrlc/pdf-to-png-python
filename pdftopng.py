'''
  Usage examples:
  python pdftopng.py document.pdf
  python pdftopng.py document.pdf -o custom_output_folder -d 600
  python pdftopng.py document.pdf -p 1-3
  python pdftopng.py --gui  
'''
import os
import sys
from PIL import Image
import fitz
import argparse
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading

def pdf_to_png(pdf_path, output_dir=None, dpi=300, page_range=None, progress_callback=None):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")

    if output_dir is None:
        output_dir = os.path.splitext(pdf_path)[0] + "_pages"

    os.makedirs(output_dir, exist_ok=True)

    doc = fitz.open(pdf_path)

    if page_range:
        start, end = page_range
        pages = range(start, min(end + 1, len(doc)))
    else:
        pages = range(len(doc))

    converted_files = []
    total_pages = len(list(pages))

    for i, page_num in enumerate(pages):
        page = doc.load_page(page_num)
        mat = fitz.Matrix(dpi/72, dpi/72)
        pix = page.get_pixmap(matrix=mat)

        output_path = os.path.join(output_dir, f"page_{page_num + 1:03d}.png")
        pix.save(output_path)
        converted_files.append(output_path)

        message = f"Converted page {page_num + 1} -> {output_path}"
        print(message)

        if progress_callback:
            progress_callback(i + 1, total_pages, message)

    doc.close()
    return converted_files


class PDFToPNGGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF to PNG Converter")
        self.root.geometry("600x500")
        self.root.resizable(True, True)

        self.pdf_path = tk.StringVar()
        self.output_path = tk.StringVar()
        self.dpi_var = tk.StringVar(value="300")
        self.page_range_var = tk.StringVar()

        self.setup_ui()

    def setup_ui(self):
        
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        
        ttk.Label(main_frame, text="PDF File:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.pdf_path, width=50).grid(row=0, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_pdf).grid(row=0, column=2, padx=5, pady=5)

        
        ttk.Label(main_frame, text="Output Directory:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.output_path, width=50).grid(row=1, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
        ttk.Button(main_frame, text="Browse", command=self.browse_output).grid(row=1, column=2, padx=5, pady=5)

        
        options_frame = ttk.LabelFrame(main_frame, text="Options", padding="10")
        options_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        options_frame.columnconfigure(1, weight=1)
        options_frame.columnconfigure(3, weight=1)

        
        ttk.Label(options_frame, text="DPI:").grid(row=0, column=0, sticky=tk.W, padx=5)
        ttk.Entry(options_frame, textvariable=self.dpi_var, width=10).grid(row=0, column=1, sticky=tk.W, padx=5)

        
        ttk.Label(options_frame, text="Page Range:").grid(row=0, column=2, sticky=tk.W, padx=5)
        ttk.Entry(options_frame, textvariable=self.page_range_var, width=15).grid(row=0, column=3, sticky=tk.W, padx=5)
        ttk.Label(options_frame, text="(e.g., '1-5' or '3', leave empty for all)").grid(row=1, column=2, columnspan=2, sticky=tk.W, padx=5)

        
        self.convert_btn = ttk.Button(main_frame, text="Convert to PNG", command=self.start_conversion)
        self.convert_btn.grid(row=3, column=0, columnspan=3, pady=20)

        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, maximum=100)
        self.progress_bar.grid(row=4, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)

        
        self.status_var = tk.StringVar(value="Ready to convert")
        self.status_label = ttk.Label(main_frame, textvariable=self.status_var)
        self.status_label.grid(row=5, column=0, columnspan=3, pady=5)

        
        results_frame = ttk.LabelFrame(main_frame, text="Conversion Results", padding="5")
        results_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)

        self.results_text = tk.Text(results_frame, height=10, wrap=tk.WORD)
        scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=scrollbar.set)

        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))

    def browse_pdf(self):
        filename = filedialog.askopenfilename(
            title="Select PDF file",
            filetypes=[("PDF files", "*.pdf"), ("All files", "*.*")]
        )
        if filename:
            self.pdf_path.set(filename)
            if not self.output_path.get():
                default_output = os.path.splitext(filename)[0] + "_pages"
                self.output_path.set(default_output)

    def browse_output(self):
        directory = filedialog.askdirectory(title="Select output directory")
        if directory:
            self.output_path.set(directory)

    def progress_callback(self, current, total, message):
        progress = (current / total) * 100
        self.progress_var.set(progress)
        self.status_var.set(f"Processing page {current} of {total}")
        self.results_text.insert(tk.END, message + "\n")
        self.results_text.see(tk.END)
        self.root.update_idletasks()

    def start_conversion(self):
        if not self.pdf_path.get():
            messagebox.showerror("Error", "Please select a PDF file")
            return

        self.convert_btn.config(state="disabled")
        self.results_text.delete(1.0, tk.END)
        self.progress_var.set(0)

        
        thread = threading.Thread(target=self.convert_pdf)
        thread.daemon = True
        thread.start()

    def convert_pdf(self):
        try:
            
            pdf_file = self.pdf_path.get()
            output_dir = self.output_path.get() if self.output_path.get() else None
            dpi = int(self.dpi_var.get()) if self.dpi_var.get() else 300

            page_range = None
            if self.page_range_var.get():
                page_str = self.page_range_var.get().strip()
                if '-' in page_str:
                    start, end = map(int, page_str.split('-'))
                    page_range = (start - 1, end - 1)
                else:
                    page_num = int(page_str) - 1
                    page_range = (page_num, page_num)

            converted_files = pdf_to_png(
                pdf_file, output_dir, dpi, page_range,
                progress_callback=self.progress_callback
            )

            self.root.after(0, lambda: self.conversion_complete(converted_files))

        except Exception as e:
            self.root.after(0, lambda: self.conversion_error(str(e)))

    def conversion_complete(self, converted_files):
        self.convert_btn.config(state="normal")
        self.status_var.set(f"Conversion complete! {len(converted_files)} pages converted.")
        self.results_text.insert(tk.END, f"\n✓ Successfully converted {len(converted_files)} pages\n")
        self.results_text.see(tk.END)
        messagebox.showinfo("Success", f"Successfully converted {len(converted_files)} pages!")

    def conversion_error(self, error_message):
        self.convert_btn.config(state="normal")
        self.status_var.set("Conversion failed")
        self.results_text.insert(tk.END, f"\n✗ Error: {error_message}\n")
        self.results_text.see(tk.END)
        messagebox.showerror("Error", f"Conversion failed: {error_message}")


def launch_gui():
    root = tk.Tk()
    app = PDFToPNGGUI(root)
    root.mainloop()



def main():
    parser = argparse.ArgumentParser(description="Convert PDF pages to PNG images")
    parser.add_argument("pdf_file", nargs='?', help="Path to the PDF file")
    parser.add_argument("-o", "--output", help="Output directory (default: PDF_name_pages)")
    parser.add_argument("-d", "--dpi", type=int, default=300, help="DPI for output images (default: 300)")
    parser.add_argument("-p", "--pages", help="Page range (e.g., '1-5' or '3')")
    parser.add_argument("--gui", action="store_true", help="Launch GUI interface")

    args = parser.parse_args()

    if args.gui:
        launch_gui()
        return

    if not args.pdf_file:
        parser.error("PDF file is required unless using --gui")

    page_range = None
    if args.pages:
        if '-' in args.pages:
            start, end = map(int, args.pages.split('-'))
            page_range = (start - 1, end - 1)
        else:
            page_num = int(args.pages) - 1
            page_range = (page_num, page_num)

    try:
        converted_files = pdf_to_png(args.pdf_file, args.output, args.dpi, page_range)
        print(f"\nSuccessfully converted {len(converted_files)} pages")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()