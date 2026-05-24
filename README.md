# PDF to PPTX Converter (High Fidelity)

A modern, web-based tool to convert PDF documents into PowerPoint (.pptx) presentations while maintaining perfect visual fidelity.

![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Python](https://img.shields.io/badge/python-3.8%2B-green.svg)
![Flask](https://img.shields.io/badge/framework-Flask-lightgrey.svg)

## 🌟 Features

- **High-Fidelity Conversion:** Each PDF page is rendered as a high-resolution image (300 DPI), ensuring that fonts, layouts, and vector graphics look exactly as they do in the original document.
- **Modern UI/UX:** A sleek, responsive web interface built with Tailwind CSS, featuring "glassmorphism" effects.
- **Drag & Drop:** Easy file uploading with a dedicated drop zone.
- **Real-time Progress:** Visual feedback during the conversion process.
- **Secure & Private:** Files are processed locally on your server.

## 🛠️ Tech Stack

- **Backend:** Python, Flask
- **PDF Processing:** [PyMuPDF (fitz)](https://github.com/pymupdf/PyMuPDF)
- **PPTX Generation:** [python-pptx](https://github.com/scanny/python-pptx)
- **Frontend:** HTML5, Tailwind CSS, JavaScript (Vanilla)
- **Icons:** FontAwesome 6

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system.

### Installation

1. **Clone the repository** (or copy the project folder):
   ```bash
   cd pdf-to-pptx-converter
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - **Windows**: `.\venv\Scripts\activate`
   - **Mac/Linux**: `source venv/bin/activate`

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. Start the Flask development server:
   ```bash
   python app.py
   ```
2. Open your web browser and navigate to:
   `http://127.0.0.1:5000`

## 📂 Project Structure

```text
pdf-to-pptx-converter/
├── app.py                # Flask application & routes
├── converter.py          # Core conversion logic
├── requirements.txt      # Python dependencies
├── static/
│   └── js/
│       └── main.js       # Client-side logic & UI interactions
├── templates/
│   └── index.html        # Main dashboard UI
├── uploads/              # Temporary storage for uploaded PDFs
└── downloads/            # Storage for converted PPTX files
```

## ⚙️ How it Works

The converter uses an **image-based approach** to ensure maximum compatibility:
1. The PDF is opened using `PyMuPDF`.
2. Each page is rendered into a high-DPI PNG image.
3. A new PowerPoint presentation is created using `python-pptx`.
4. Slides are automatically sized to match the PDF page dimensions.
5. Each rendered image is placed on a slide, covering the full area.

## 📝 License

This project is open-source and available under the [MIT License](LICENSE).

---
*Created with ❤️ for high-quality presentations.*
