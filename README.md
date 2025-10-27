# PDF Booklet Splitter

🔄 Convert signature-printed booklet PDFs into sequential reading order

## Description

A Python tool that processes booklet-style PDFs where each physical page contains 2 book pages arranged side-by-side in signature printing order (saddle-stitched format). Splits and reorders pages for normal sequential reading.

## Problem Solved

**Before**: Booklet PDF with signature printing order  
`Page 1: [Last][First] | Page 2: [Second][Second-to-last] | Page 3: [Third-to-last][Third]...`

**After**: Normal sequential PDF  
`Page 1: [First] | Page 2: [Second] | Page 3: [Third] | Page 4: [Fourth]...`

## Quick Start

```bash
# Install dependencies
pip install PyPDF2

# Place your booklet PDF in the project folder
# Run the script
python split_booklet.py
```

**Output**: `output/output_split.pdf` with pages in correct reading order

## How It Works

1. **Detects** signature printing pattern automatically
2. **Splits** each physical page into left/right halves  
3. **Reorders** pages according to booklet binding math
4. **Exports** clean sequential PDF

## Use Cases

✅ Scanned booklets and magazines  
✅ Print-ready PDFs in signature format  
✅ Digital books with booklet layout  
✅ Academic papers in booklet form

## Algorithm

For booklet with `n` book pages, physical page `i`:
- **Even pages**: Left=`n-i-1`, Right=`i`
- **Odd pages**: Left=`i`, Right=`n-i-1`

## Files

```
📁 Project/
├── 📄 split_booklet.py    # Main conversion script
├── 📄 your-booklet.pdf    # Input: place any booklet PDF here
├── 📁 output/
│   └── 📄 output_split.pdf # Output: sequential pages
└── 📄 README.md          # This guide
```

Perfect for digitizing booklets, magazines, or any signature-printed material! 📚➡️📖
