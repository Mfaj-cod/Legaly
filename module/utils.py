import re

def clean_whitespace(text: str) -> str:
    # Replace multiple newlines with a single newline
    text = re.sub(r'\n\s*\n', '\n\n', text)
    # Strip leading/trailing spaces on each line
    text = "\n".join([line.strip() for line in text.splitlines()])
    return text

def remove_markdown(text: str) -> str:
    # Remove code blocks
    text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    # Remove bold/italic markdown
    text = re.sub(r'\*\*|\*|__|_', '', text)
    # Remove headers (#)
    text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)
    return text

def flatten_tables(text: str) -> str:
    lines = text.splitlines()
    clean_lines = []
    for line in lines:
        # Skip table separator rows
        if re.match(r'^\s*\|[-\s|]+\|\s*$', line):
            continue
        # Remove table pipes and extra spaces
        line = re.sub(r'\s*\|\s*', ' | ', line)
        clean_lines.append(line.strip())
    return "\n".join(clean_lines)

def clean_model_output(text: str) -> str:
    text = clean_whitespace(text)
    text = remove_markdown(text)
    text = flatten_tables(text)
    return text



def structure_ipc_output(raw_text):
    """
    Takes raw text from your model and converts it into structured sections:
    1. Summary Table
    2. Full Text of Section
    3. Essential Elements
    """
    
    # 1. Extract section summaries (basic regex matching Section numbers and headings)
    summary_pattern = r"(Section[s]*\s[\d\-\,]+)\s*\|\s*([^\|]+)\s*\|\s*([^\|]+)\s*\|\s*([^\|]+)"
    summary_matches = re.findall(summary_pattern, raw_text)
    summary_table = []
    for match in summary_matches:
        summary_table.append({
            "IPC_Provision": match[0].strip(),
            "Title": match[1].strip(),
            "Key_Elements": match[2].strip(),
            "Punishment": match[3].strip()
        })
    
    # 2. Extract full section text
    full_text_pattern = r"Section\s*([\d]+)\s*–\s*“([^”]+)”"
    full_text_match = re.search(full_text_pattern, raw_text)
    section_full_text = {}
    if full_text_match:
        section_full_text = {
            "Section": full_text_match.group(1),
            "Title": "Theft",
            "Text": full_text_match.group(2)
        }
    
    # 3. Extract essential elements
    element_pattern = r"\d+\.\s*([^\|]+)\s*\|\s*([^\|]+)"
    elements_matches = re.findall(element_pattern, raw_text)
    section_elements = []
    for match in elements_matches:
        section_elements.append({
            "Element": match[0].strip(),
            "Explanation": match[1].strip()
        })
    
    return {
        "summary_table": summary_table,
        "full_text": section_full_text,
        "elements": section_elements
    }
