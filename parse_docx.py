import zipfile
import re
import sys

def extract_text(docx_path):
    try:
        with zipfile.ZipFile(docx_path) as z:
            # document.xml contains the main text
            xml_content = z.read('word/document.xml').decode('utf-8')
            
            # Use regex to strip out XML tags but keep contents
            # w:t tags usually contain the actual text, separated by other tags
            # Replace tags with spaces to avoid joining words incorrectly
            text_with_spaces = re.sub(r'<[^>]+>', ' ', xml_content)
            
            # Normalize whitespace
            clean_text = re.sub(r'\s+', ' ', text_with_spaces).strip()
            print(clean_text)
    except Exception as e:
        print(f"Error reading docx: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        extract_text(sys.argv[1])
    else:
        print("Please provide a path to a .docx file")
