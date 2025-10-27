import PyPDF2
import io
from pathlib import Path
from PyPDF2 import Transformation

def extract_booklet_pages(input_pdf_path, output_folder):
    """Split booklet PDF with signature printing into sequential pages"""
    
    output_path = Path(output_folder)
    output_path.mkdir(exist_ok=True)
    
    # Load PDF into memory
    pdf_content = Path(input_pdf_path).read_bytes()
    reader = PyPDF2.PdfReader(io.BytesIO(pdf_content))
    
    n_physical = len(reader.pages)
    n_book = n_physical * 2
    
    print(f"Physical pages: {n_physical}, Book pages: {n_book}")
    
    writer = PyPDF2.PdfWriter()
    ordered_pages = [None] * n_book
    
    # Process each physical page and split it
    for i in range(n_physical):
        page = reader.pages[i]
        
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        half_w = w / 2
        
        # Create left half
        left = PyPDF2.PageObject.create_blank_page(width=half_w, height=h)
        left.merge_page(page)
        left.mediabox.lower_left = (0, 0)
        left.mediabox.upper_right = (half_w, h)
        
        # Create right half with translation
        right = PyPDF2.PageObject.create_blank_page(width=half_w, height=h)
        temp = PyPDF2.PageObject.create_blank_page(width=w, height=h)
        temp.merge_page(page)
        temp.add_transformation(Transformation().translate(tx=-half_w, ty=0))
        right.merge_page(temp)
        right.mediabox.lower_left = (0, 0)
        right.mediabox.upper_right = (half_w, h)
        
        # Signature printing positions
        if i % 2 == 0:
            left_pos, right_pos = n_book - i - 1, i
        else:
            left_pos, right_pos = i, n_book - i - 1
            
        ordered_pages[left_pos] = left
        ordered_pages[right_pos] = right
        print(f"Page {i+1}: Left->Book{left_pos+1}, Right->Book{right_pos+1}")
    
    # Write output
    for page in ordered_pages:
        if page:
            writer.add_page(page)
    
    output_file = output_path / "output_split.pdf"
    with open(output_file, 'wb') as f:
        writer.write(f)
    
    print(f"Saved: {output_file} ({len([p for p in ordered_pages if p])} pages)")

if __name__ == "__main__":
    # Look for any booklet PDF file
    pdf_files = list(Path(".").glob("*.pdf"))
    
    if pdf_files:
        input_pdf = pdf_files[0]  # Use the first PDF found
        print(f"Processing: {input_pdf}")
        extract_booklet_pages(str(input_pdf), "output")
    else:
        print("No PDF files found in current directory")
        print("Please place your booklet PDF file here and run again")