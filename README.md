# LinkedIn Text Formatter

A minimal-friction CLI tool that converts Markdown-style text formatting to LinkedIn-compatible Unicode characters. Perfect for creating bold and italic text in LinkedIn posts, comments, and messages.

## Why This Tool?

LinkedIn doesn't support native Markdown or HTML formatting, but it does display Unicode Mathematical Alphanumeric Symbols. This tool converts your familiar Markdown syntax into these special Unicode characters that LinkedIn renders as bold and italic text.

## Features

- ✨ **Bold text**: `**text**` → 𝗯𝗼𝗹𝗱
- ✨ **Italic text**: `*text*` or `_text_` → 𝘪𝘵𝘢𝘭𝘪𝘤
- ✨ **Bold+Italic**: `***text***` → 𝑩𝒐𝒍𝒅𝑰𝒕𝒂𝒍𝒊𝒄
- ✨ **Monospace/Code**: `` `text` `` → 𝚌𝚘𝚍𝚎
- ✨ **Strikethrough**: `~~text~~` → ̶t̶e̶x̶t̶
- 📋 **Auto-clipboard**: Automatically copies formatted text for instant pasting
- 🚀 **Zero friction**: Pipe text directly or read from files
- 🔧 **Extensible**: Modular design for adding future formatting options

## Installation

### From PyPI (recommended)

```bash
pip install linkedin-formatter
```

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/linkedin-formatter.git
cd linkedin-formatter

# Install in development mode
pip install -e .
```

### Manual Installation

```bash
# Download and install dependencies
pip install -r requirements.txt
```

## Usage

### From stdin (pipe)

```bash
echo "This is **bold** and *italic* text" | python linkedin_format.py
```

### From file

```bash
python linkedin_format.py post.txt
```

### Direct text argument

```bash
python linkedin_format.py "My **awesome** LinkedIn post with *emphasis*"
```

### Output

The tool will:
1. Print the formatted text to stdout
2. Automatically copy it to your clipboard
3. Show a success message

Simply paste (Ctrl+V / Cmd+V) directly into LinkedIn!

## Formatting Syntax

| Markdown | Result | Example |
|----------|--------|---------|
| `**text**` | 𝗯𝗼𝗹𝗱 | `**Hello**` → 𝗛𝗲𝗹𝗹𝗼 |
| `*text*` | 𝘪𝘵𝘢𝘭𝘪𝘤 | `*Hello*` → 𝘏𝘦𝘭𝘭𝘰 |
| `_text_` | 𝘪𝘵𝘢𝘭𝘪𝘤 | `_Hello_` → 𝘏𝘦𝘭𝘭𝘰 |
| `***text***` | 𝑩𝒐𝒍𝒅 𝑰𝒕𝒂𝒍𝒊𝒄 | `***Hello***` → 𝑯𝒆𝒍𝒍𝒐 |
| `` `text` `` | 𝚖𝚘𝚗𝚘𝚜𝚙𝚊𝚌𝚎 | `` `code` `` → 𝚌𝚘𝚍𝚎 |
| `~~text~~` | ̶s̶t̶r̶i̶k̶e̶ | `~~Hello~~` → ̶H̶e̶l̶l̶o̶ |

## Examples

### Input
```
Check out my **new project**!

Key features:
- *Fast* performance
- **Easy** to use
- _Extensible_ architecture

Numbers work too: **2026** goals!
```

### Output
```
Check out my 𝗻𝗲𝘄 𝗽𝗿𝗼𝗷𝗲𝗰𝘁!

Key features:
- 𝘍𝘢𝘴𝘵 performance
- 𝗘𝗮𝘀𝘆 to use
- 𝘌𝘹𝘵𝘦𝘯𝘴𝘪𝘣𝘭𝘦 architecture

Numbers work too: 𝟮𝟬𝟮𝟲 goals!
```

## How It Works

The tool uses Unicode Mathematical Alphanumeric Symbols to create visual formatting:

- **Bold**: Maps characters to Unicode Mathematical Bold (U+1D400 - U+1D7FF)
  - `A-Z` → U+1D400 - U+1D419
  - `a-z` → U+1D41A - U+1D433
  - `0-9` → U+1D7CE - U+1D7D7

- **Italic**: Maps characters to Unicode Mathematical Italic (U+1D434 - U+1D7FF)
  - `A-Z` → U+1D434 - U+1D44D
  - `a-z` → U+1D44E - U+1D467

## Limitations

- Numbers can only be formatted as bold (italic numbers not available in Unicode)
- Special characters and punctuation remain unchanged
- Some rare Unicode characters may not be supported
- Nested formatting (e.g., `***bold italic***`) is not currently supported

## Project Structure

```
linkedin-formatter/
├── README.md           # This file
├── requirements.txt    # Python dependencies
├── linkedin_format.py  # Main CLI script
└── formatter.py        # Core formatting logic
```

## Extensibility

The tool is designed to be easily extended with additional formatting options:

1. **Add new formatters**: Edit `formatter.py` to add new conversion functions
2. **Add new patterns**: Update the regex patterns in `formatter.py`
3. **Chain formatters**: The modular design allows combining multiple formatters

Future additions could include:
- Monospace/code formatting
- Combined bold+italic
- Strikethrough (if Unicode supports it)
- Custom character replacements

## License

Free to use and modify. No warranty provided.

## Contributing

Feel free to submit issues or pull requests for:
- Bug fixes
- New formatting options
- Performance improvements
- Better error handling

---

Made with ❤️ for LinkedIn content creators
