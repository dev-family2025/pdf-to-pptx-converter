import fitz  # PyMuPDF
from pptx import Presentation
from pptx.util import Inches
import os
import io
from PIL import Image

class PDFConverter:
    def __init__(self, dpi=300):
        self.dpi = dpi

    def convert_to_pptx(self, pdf_path, output_path):
        """
        Converts a PDF file to a PPTX file where each page is a high-resolution image.
        """
        # Open the PDF
        pdf_document = fitz.open(pdf_path)
        
        # Create a new presentation
        prs = Presentation()
        
        # Remove the default first slide if it exists (usually a title slide)
        # However, python-pptx starts with no slides by default.
        
        for page_num in range(len(pdf_document)):
            page = pdf_document.load_page(page_num)
            
            # Render page to a pixmap (image)
            pix = page.get_pixmap(dpi=self.dpi)
            
            # Convert pixmap to image bytes
            img_data = pix.tobytes("png")
            img_io = io.BytesIO(img_data)
            
            # Open with PIL to get dimensions
            with Image.open(img_io) as img:
                width, height = img.size
                
                # Set slide dimensions to match page aspect ratio
                # Slide dimensions are in EMUs (1 inch = 914400 EMUs)
                # We can set the presentation slide width/height
                # Note: Setting it for the whole presentation might be problematic if pages vary,
                # but usually PDFs for presentations have consistent sizes.
                if page_num == 0:
                    prs.slide_width = Inches(width / self.dpi)
                    prs.slide_height = Inches(height / self.dpi)
            
            # Add a blank slide layout
            # Layout 6 is usually "Blank" in default templates
            blank_slide_layout = prs.slide_layouts[6]
            slide = prs.slides.add_slide(blank_slide_layout)
            
            # Insert the image to cover the entire slide
            img_io.seek(0)
            slide.shapes.add_picture(img_io, 0, 0, width=prs.slide_width, height=prs.slide_height)
        
        # Save the presentation
        prs.save(output_path)
        pdf_document.close()
        return output_path

if __name__ == "__main__":
    # Quick test if run standalone
    # converter = PDFConverter()
    # converter.convert_to_pptx("test.pdf", "test.pptx")
    pass
