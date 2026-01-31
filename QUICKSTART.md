# Quick Start Guide - LinkedIn Text Formatter

## Installation

```bash
cd linkedin-formatter
pip install -r requirements.txt
```

## Usage Examples

### 1. Pipe text directly
```bash
echo "This is **bold** and *italic*" | python linkedin_format.py
```

### 2. Direct text argument
```bash
python linkedin_format.py "My **awesome** post"
```

### 3. From a file
```bash
python linkedin_format.py mypost.txt
```

### 4. With options
```bash
# Verbose mode
python linkedin_format.py "Text" --verbose

# Skip clipboard
python linkedin_format.py "Text" --no-clipboard
```

## Formatting Syntax

- `**text**` → **𝗯𝗼𝗹𝗱**
- `*text*` → *𝘪𝘵𝘢𝘭𝘪𝘤*
- `_text_` → *𝘪𝘵𝘢𝘭𝘪𝘤* (alternative)

## Output

The tool automatically:
1. Prints formatted text to stdout
2. Copies it to your clipboard
3. Ready to paste into LinkedIn!

## Extending the Tool

See `example_extension.py` for how to add custom formatters:

```python
from formatter import add_custom_formatter

def my_custom_formatter(text: str) -> str:
    # Your custom Unicode mapping
    return text.upper()

add_custom_formatter('custom', my_custom_formatter)
```

The modular design makes it easy to add:
- Strikethrough
- Monospace/code formatting
- Combined bold+italic
- Any custom Unicode transformations

## Project Files

- `linkedin_format.py` - CLI interface
- `formatter.py` - Core formatting logic with extensible registry
- `requirements.txt` - Dependencies (just pyperclip)
- `README.md` - Full documentation
- `example_extension.py` - Extensibility examples
- `test_post.txt` - Sample test file

Enjoy formatting your LinkedIn posts! 🚀
