import pdfplumber
import re

def extract_text_from_pdf(pdf_path, output_txt_path='sample_text.txt'):
    with pdfplumber.open(pdf_path) as pdf:
        full_text = ''
        for page in pdf.pages:
            page_text = page.extract_text()

            lines = page_text.split('\n')
            sanitized_lines = []
            for line in lines:
                if "Transaction Statement for" in line:
                    line = re.sub(r'for\s+\S+', 'for **********', line)
                sanitized_lines.append(line)

            full_text += '\n'.join(sanitized_lines) + '\n'

    with open(output_txt_path, 'w', encoding='utf-8') as f:
        f.write(full_text)

    print(f"✅ Text extracted and saved to {output_txt_path}")
    return full_text
