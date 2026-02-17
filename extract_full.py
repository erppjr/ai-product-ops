
import zipfile
import xml.etree.ElementTree as ET
import sys
import os

def extract_full_text(path, output_path):
    try:
        if not os.path.exists(path):
            return f"Error: File not found: {path}"
        
        text_content = []
        
        with zipfile.ZipFile(path) as docx:
            # List all files to check for headers/footers/footnotes if needed
            # But usually code is in the main document or maybe an embedded file?
            # Let's verify file list first
            print("Files in docx archive:")
            print("\n".join(docx.namelist()))
            
            try:
                xml_content = docx.read('word/document.xml')
                tree = ET.fromstring(xml_content)
                
                for elem in tree.iter():
                    tag = elem.tag
                    if tag.endswith('}p'):
                        text_content.append('\n')
                    elif tag.endswith('}t'):
                        if elem.text:
                            text_content.append(elem.text)
                    elif tag.endswith('}br'):
                        text_content.append('\n')
                    elif tag.endswith('}tab'):
                        text_content.append('\t')
                        
            except KeyError:
                text_content.append("[No word/document.xml found]")

        full_text = ''.join(text_content)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(full_text)
            
        return f"Extracted {len(full_text)} characters to {output_path}"

    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(extract_full_text(sys.argv[1], sys.argv[2]))
    else:
        print("Usage: python extract_full.py <docx_path> <output_txt_path>")
