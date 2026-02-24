"""Fix Django template files - consolidate split {{ }} tags to single lines and add spaces around == operators."""
import re
import os

TEMPLATES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates', 'library')

def fix_split_template_vars(content):
    """Fix {{ variable }} tags that are split across multiple lines."""
    # Pattern: {{ at end of line, then whitespace/newline, then variable_name }}
    # This matches {{ followed by optional whitespace, newline, whitespace, then content up to }}
    content = re.sub(
        r'\{\{\s*\n\s*(.*?)\s*\}\}',
        lambda m: '{{ ' + m.group(1).strip() + ' }}',
        content
    )
    return content

def fix_comparison_operators(content):
    """Add spaces around == in {% if %} tags."""
    # Fix ==  without spaces in {% if %} tags
    content = re.sub(
        r'\{%\s*if\s+(.*?)==(.*?)\s*%\}',
        lambda m: '{%% if %s == %s %%}' % (m.group(1).rstrip(), m.group(2).lstrip()),
        content
    )
    return content

def fix_file(filepath):
    print(f"Processing: {filepath}")
    with open(filepath, 'r', encoding='utf-8') as f:
        original = f.read()
    
    content = original
    content = fix_split_template_vars(content)
    content = fix_comparison_operators(content)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  FIXED: {filepath}")
    else:
        print(f"  OK: No changes needed")

# Fix all HTML template files
for filename in os.listdir(TEMPLATES_DIR):
    if filename.endswith('.html'):
        fix_file(os.path.join(TEMPLATES_DIR, filename))

# Also check base.html
base_path = os.path.join(os.path.dirname(TEMPLATES_DIR), 'base.html')
if os.path.exists(base_path):
    fix_file(base_path)

print("\nDone! All template files processed.")
