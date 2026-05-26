import os
import sys
import re
import subprocess

def slugify(text):
    """Converts heading text into a clean filename (e.g., 'API Config' -> 'api-config')"""
    text = text.lower().strip()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'[\s-]+', '-', text)
    return text

def convert_and_split(docx_path):
    if not os.path.exists(docx_path):
        print(f"Error: File '{docx_path}' not found.")
        sys.exit(1)

    base_name = os.path.splitext(os.path.basename(docx_path))[0]
    temp_adoc = f"temp_{base_name}.adoc"
    images_dir = "./images"

    print(f"Phase 1: Running Pandoc to extract images and generate base text...")
    # Execute Pandoc to extract images into /images and create a single raw .adoc file
    try:
        subprocess.run([
            "pandoc", 
            f"--extract-media={images_dir}", 
            "-f", "docx", 
            "-t", "asciidoc", 
            docx_path, 
            "-o", temp_adoc
        ], check=True)
    except subprocess.CalledProcessError:
        print("Error: Pandoc execution failed. Ensure Pandoc is installed and in your PATH.")
        sys.exit(1)

    print("Phase 2: Parsing text and slicing by headings...")
    
    # Track files we create to build a master index file later
    include_files = []
    current_file = None
    document_title = "System Documentation"

    with open(temp_adoc, "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:
        # Detect Document Title (= Document Title)
        if line.startswith("= ") and not line.startswith("== "):
            document_title = line.replace("= ", "").strip()
            continue

        # Detect a Level 1 Heading (== Heading Name) to split on
        # You can change this to "===" if you prefer splitting on deeper sub-headings
        if line.startswith("== "):
            heading_text = line.replace("== ", "").strip()
            file_slug = slugify(heading_text)
            filename = f"{file_slug}.adoc"
            
            if current_file:
                current_file.close()
            
            print(f"Creating module: {filename} -> ({heading_text})")
            current_file = open(filename, "w", encoding="utf-8")
            include_files.append(filename)
            
            # Write the heading at the top of the new file
            current_file.write(line)
            continue

        # If we have an active file stream, write the line to it
        if current_file:
            current_file.write(line)
        else:
            # Catch paragraphs before the first heading and put them in an introduction file
            if line.strip():
                filename = "introduction.adoc"
                print(f"Creating initial module: {filename}")
                current_file = open(filename, "w", encoding="utf-8")
                include_files.append(filename)
                current_file.write(line)

    if current_file:
        current_file.close()

    print("Phase 3: Generating master index.adoc file...")
    # Assemble everything into a clean master file using AsciiDoc include directives
    with open("index.adoc", "w", encoding="utf-8") as index:
        index.write(f"= {document_title}\n")
        index.write(":toc: left\n\n")
        for inc in include_files:
            index.write(f"include::{inc}[]\n\n")


    if os.path.exists(temp_adoc):
        os.remove(temp_adoc)

    print("Migration complete successfully!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python migrate.py [document.docx]")
    convert_and_split(sys.argv[1])
