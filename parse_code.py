
import os
import re

def extract_files_from_text(source_file):
    with open(source_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # Known filenames to look for to start a block
    # Based on the read of full_content.txt
    known_files = [
        "requirements.txt",
        ".gitignore",
        ".streamlit/config.toml",
        "utils/economics.py",
        "utils/reporting.py",
        "utils/__init__.py",
        "app.py",
        "pages/1_home_framework.py",
        "pages/2_simulador_ti_vs_si.py",
        "pages/3_disenador_producto.py",
        "pages/4_auditoria_reporte.py",
        "README.md"
    ]

    current_file = None
    file_content = []
    
    # We need to be careful. The format in the text file seems to be:
    # FILENAME
    # <tabs/spaces> CONTENT
    
    # However, valid lines in the code might be empty.
    # We'll state that a new file starts when we hit a line that EXACTLY matches a known filename
    # (or maybe with surrounding whitespace stripped).
    
    for line in lines:
        stripped = line.strip()
        
        if stripped in known_files:
            # If we were building a file, save it
            if current_file:
                save_file(current_file, file_content)
            
            # Start new file
            current_file = stripped
            file_content = []
            print(f"Found start of {current_file}")
            continue
            
        if current_file:
            # It's content.
            # The content seems to be indented in the extraction.
            # We should try to determine common indentation and strip it?
            # Or just strip leading whitespace if it looks like the user pasted it with indentation?
            # Let's look at the sample:
            # 254: 																import streamlit as st
            # There are many tabs/spaces.
            # We should probably strip the LEADING tabs/spaces that are common? 
            # Or just strip all leading whitespace? No, python relies on indentation.
            # We should detect the indentation of the first line and strip that amount from all lines.
            
            file_content.append(line)

    # Save last file
    if current_file:
        save_file(current_file, file_content)

def save_file(filename, content_lines):
    # Determine base indentation
    # Find first non-empty line
    base_indent = ""
    for line in content_lines:
        if line.strip():
            # count leading whitespace
            match = re.match(r'^(\s+)', line)
            if match:
                base_indent = match.group(1)
            break
            
    # Remove base indentation
    cleaned_lines = []
    for line in content_lines:
        if line.startswith(base_indent):
            cleaned_lines.append(line[len(base_indent):])
        else:
            # If it doesn't match base indent but is empty or just whitespace, just put empty
            if not line.strip():
                cleaned_lines.append("\n")
            else:
                # This shouldn't happen for well formatted blocks, but if it does, keep as is
                cleaned_lines.append(line)

    # Create directory if needed
    dir_name = os.path.dirname(filename)
    if dir_name:
        os.makedirs(dir_name, exist_ok=True)
        
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("".join(cleaned_lines))
    
    print(f"Saved {filename}")

if __name__ == "__main__":
    extract_files_from_text("full_content.txt")
