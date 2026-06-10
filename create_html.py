import markdown
import sys

md_path = r"C:\Users\Adrienjoe\.gemini\antigravity\brain\ee108037-8e5b-453c-8856-d6e51db2fe56\artifacts\week_3_mcu_guide.md"
html_path = r"C:\Users\Adrienjoe\OneDrive\Desktop\CSIR\Anti\week_3_mcu_guide.html"

with open(md_path, 'r', encoding='utf-8') as f:
    text = f.read()

# Convert markdown to html
html = markdown.markdown(text, extensions=['fenced_code', 'tables'])
html = f"<html><head><meta charset='utf-8'></head><body>{html}</body></html>"

with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)
