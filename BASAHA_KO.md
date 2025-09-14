# PDF to PNG Converter

A Python tool for converting PDF documents to PNG images with both command-line and GUI interfaces.

## Features

- Convert PDF pages to high-quality PNG images
- Command-line interface for batch processing
- Graphical user interface for easy use
- Customizable DPI settings
- Page range selection
- Progress tracking
- Automatic output directory creation

## Requirements

- Python 3.6+
- Required packages:
  - `PyMuPDF` (fitz)
  - `Pillow` (PIL)
  - `tkinter` (usually included with Python)

## Installation

Check if tkinter exists:

```bash
python -m tkinter # This should open a window.
```

Install the required dependencies:

```bash
pip install PyMuPDF Pillow
```

Add `pip install tk` above if not installed.

## Usage

### Command Line Interface

**Basic usage:**

```bash
python pdftopng.py document.pdf
```

**With custom output directory:**

```bash
python pdftopng.py document.pdf -o custom_output_folder
```

**With custom DPI:**

```bash
python pdftopng.py document.pdf -d 600
```

**Convert specific pages:**

```bash
python pdftopng.py document.pdf -p 1-3
```

**Convert single page:**

```bash
python pdftopng.py document.pdf -p 5
```

### Graphical User Interface

Launch the GUI:

```bash
python pdftopng.py --gui
```

The GUI provides:

- File browser for PDF selection
- Output directory selection
- DPI adjustment
- Page range specification
- Real-time progress tracking
- Conversion results display

### Command Line Options

| Option         | Description                     | Default            |
| -------------- | ------------------------------- | ------------------ |
| `pdf_file`     | Path to the PDF file            | Required           |
| `-o, --output` | Output directory                | `{pdf_name}_pages` |
| `-d, --dpi`    | DPI for output images           | 300                |
| `-p, --pages`  | Page range (e.g., '1-5' or '3') | All pages          |
| `--gui`        | Launch GUI interface            | False              |

## Output

- PNG files are named as `page_001.png`, `page_002.png`, etc.
- Default output directory: `{original_filename}_pages`
- Images maintain aspect ratio and quality based on DPI setting

## Examples

```bash
# Convert all pages at 300 DPI
python pdftopng.py document.pdf

# Convert pages 1-10 at 600 DPI to specific folder
python pdftopng.py document.pdf -o high_res_pages -d 600 -p 1-10

# Convert only page 5
python pdftopng.py document.pdf -p 5

# Launch GUI for interactive use
python pdftopng.py --gui
```

## Error Handling

The tool includes comprehensive error handling for:

- Missing PDF files
- Invalid page ranges
- Permission issues
- Corrupted PDF files
- Insufficient disk space
