# PDF Merger for Duplex Printing

Merges all PDF files from subfolders into a single PDF, automatically adding blank pages after files with odd page counts to ensure proper double-sided (duplex) printing.

## Why?

When printing multiple PDF documents double-sided, a file with an odd number of pages will cause the next file to start on the back of the previous file's last page. This script prevents that by inserting blank pages where needed.

## Installation

```bash
pip install pypdf reportlab
```

## Usage

```bash
# Use current directory, output to merged_duplex.pdf
python script.py

# Specify folder and output file
python script.py --folder "C:/Documents/PDFs" --output "combined.pdf"

# Short flags
python script.py -f "./my_pdfs" -o "output.pdf"
```

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `-f`, `--folder` | Root folder containing subfolders with PDFs | Current directory |
| `-o`, `--output` | Output file name | `merged_duplex.pdf` |

## How It Works

1. Recursively scans all subfolders for PDF files
2. Sorts files alphabetically by folder, then by filename
3. Merges all PDFs into one
4. Adds a blank A4 page after any file with an odd page count
5. Saves the final merged PDF

## Example Output

```
Root folder : C:\Documents\PDFs
Output file : C:\Documents\merged_duplex.pdf

Found 5 PDF file(s). Starting merge...

[1/5] Adding: Chapter1/intro.pdf (3 pages) → Added 1 blank page (odd page count)
[2/5] Adding: Chapter1/summary.pdf (2 pages)
[3/5] Adding: Chapter2/content.pdf (7 pages) → Added 1 blank page (odd page count)
[4/5] Adding: Chapter2/appendix.pdf (4 pages)
[5/5] Adding: Chapter3/final.pdf (1 pages) → Added 1 blank page (odd page count)

✅ Done! Merged PDF saved to: C:\Documents\merged_duplex.pdf
   Total pages in output: 20
```

## License

MIT
