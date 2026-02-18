"""
PDF Merger for Duplex (Double-sided) Printing
=============================================
Merges all PDF files from subfolders into one PDF.
If a file has an odd number of pages, a blank page is added
so it doesn't bleed into the next file when printing double-sided.

Usage:
    python merge_pdfs_duplex.py
    python merge_pdfs_duplex.py --folder "C:/my_folder" --output "merged.pdf"
"""

import os
import argparse
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import io


def create_blank_page():
    """Create a blank A4 page as a PDF byte stream."""
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    c.showPage()  # Must call showPage to create an actual page
    c.save()
    packet.seek(0)
    return PdfReader(packet).pages[0]


def get_pdf_files(root_folder):
    """
    Walk through all subfolders and collect PDF files.
    Returns a list of (subfolder_name, file_path) tuples, sorted by folder then filename.
    """
    pdf_files = []
    for dirpath, dirnames, filenames in os.walk(root_folder):
        dirnames.sort()  # Sort subfolders alphabetically
        pdf_in_dir = sorted([
            (os.path.basename(dirpath), os.path.join(dirpath, f))
            for f in filenames
            if f.lower().endswith('.pdf')
        ])
        pdf_files.extend(pdf_in_dir)
    return pdf_files


def merge_pdfs_for_duplex(root_folder, output_path):
    """
    Merge all PDFs found in subfolders of root_folder.
    Adds a blank page after any file with an odd page count.
    """
    pdf_files = get_pdf_files(root_folder)

    if not pdf_files:
        print("No PDF files found in the specified folder.")
        return

    writer = PdfWriter()
    blank_page = create_blank_page()

    total_files = len(pdf_files)
    print(f"\nFound {total_files} PDF file(s). Starting merge...\n")

    for i, (folder_name, file_path) in enumerate(pdf_files, 1):
        try:
            reader = PdfReader(file_path)
            num_pages = len(reader.pages)
            filename = os.path.basename(file_path)

            print(f"[{i}/{total_files}] Adding: {folder_name}/{filename} ({num_pages} pages)", end="")

            for page in reader.pages:
                writer.add_page(page)

            # If odd number of pages, add a blank page for duplex printing
            if num_pages % 2 != 0:
                writer.add_page(blank_page)
                print(f" → Added 1 blank page (odd page count)", end="")

            print()  # newline

        except Exception as e:
            print(f"\n  ⚠ Skipped (error reading file): {e}")

    # Save the merged PDF
    with open(output_path, "wb") as output_file:
        writer.write(output_file)

    total_pages = len(writer.pages)
    print(f"\n✅ Done! Merged PDF saved to: {output_path}")
    print(f"   Total pages in output: {total_pages}")


def main():
    parser = argparse.ArgumentParser(
        description="Merge PDFs from subfolders for duplex (double-sided) printing."
    )
    parser.add_argument(
        "--folder", "-f",
        default=".",
        help="Root folder containing subfolders with PDFs (default: current directory)"
    )
    parser.add_argument(
        "--output", "-o",
        default="merged_duplex.pdf",
        help="Output file name (default: merged_duplex.pdf)"
    )
    args = parser.parse_args()

    root_folder = os.path.abspath(args.folder)
    output_path = os.path.abspath(args.output)

    if not os.path.isdir(root_folder):
        print(f"Error: Folder '{root_folder}' does not exist.")
        return

    print(f"Root folder : {root_folder}")
    print(f"Output file : {output_path}")

    merge_pdfs_for_duplex(root_folder, output_path)


if __name__ == "__main__":
    main()