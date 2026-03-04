#!/usr/bin/env python3
"""Convert PDF to PNG images for visual inspection."""

try:
    from pdf2image import convert_from_path
    use_pdf2image = True
except ImportError:
    use_pdf2image = False
    import fitz  # PyMuPDF

import os

def convert_pdf_to_images(pdf_path, output_dir='pdf_pages', dpi=150):
    """Convert PDF to PNG images."""
    os.makedirs(output_dir, exist_ok=True)

    if use_pdf2image:
        print(f"Using pdf2image to convert {pdf_path} to PNG at {dpi} DPI...")
        images = convert_from_path(pdf_path, dpi=dpi)

        for i, image in enumerate(images, 1):
            image_path = os.path.join(output_dir, f'page_{i:03d}.png')
            image.save(image_path, 'PNG')
            print(f"✓ Saved page {i} to {image_path}")
    else:
        print(f"Using PyMuPDF to convert {pdf_path} to PNG at {dpi} DPI...")
        doc = fitz.open(pdf_path)

        for i, page in enumerate(doc, 1):
            # Set zoom level for DPI (standard is 72 DPI, so multiply by dpi/72)
            zoom = dpi / 72
            mat = fitz.Matrix(zoom, zoom)
            pix = page.get_pixmap(matrix=mat)

            image_path = os.path.join(output_dir, f'page_{i:03d}.png')
            pix.save(image_path)
            print(f"✓ Saved page {i} to {image_path}")

        doc.close()

    print(f"\n✓ Conversion complete! {len(images) if use_pdf2image else doc.page_count} pages saved to {output_dir}/")
    return output_dir

if __name__ == '__main__':
    output_dir = convert_pdf_to_images('paper.pdf', dpi=150)
    print(f"\nPDF pages converted and ready for inspection in: {output_dir}/")
