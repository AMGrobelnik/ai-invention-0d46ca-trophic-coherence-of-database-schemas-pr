#!/usr/bin/env python3
"""Extract text from PDF for content review."""

import fitz

def extract_pdf_text(pdf_path):
    """Extract all text from PDF."""
    doc = fitz.open(pdf_path)
    full_text = []

    for page_num, page in enumerate(doc, 1):
        text = page.get_text()
        full_text.append(f"\n{'='*60}\nPAGE {page_num}\n{'='*60}\n{text}")

    return '\n'.join(full_text)

if __name__ == '__main__':
    text = extract_pdf_text('paper.pdf')

    # Save to file for review
    with open('paper_text_extracted.txt', 'w') as f:
        f.write(text)

    # Print info
    print(f"✓ Text extracted from paper.pdf")
    print(f"Total characters: {len(text):,}")
    print(f"Saved to: paper_text_extracted.txt")

    # Print first few sections for quick review
    lines = text.split('\n')
    print(f"\nFirst 100 lines of extracted content:")
    print('\n'.join(lines[:100]))
