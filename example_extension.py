#!/usr/bin/env python3
"""
Example: Extending the LinkedIn formatter with custom formatters

This demonstrates how to add new formatting types to the tool.
"""

from formatter import add_custom_formatter, convert_markdown_to_linkedin, process_markdown_pattern


# Example 1: Add a simple custom formatter
def format_strikethrough(text: str) -> str:
    """
    Example custom formatter for strikethrough using Unicode.
    Uses Unicode Combining Long Stroke Overlay (U+0336)
    """
    return ''.join(char + '\u0336' for char in text)


# Register the custom formatter
add_custom_formatter('strikethrough', format_strikethrough)

# Now you can use it programmatically
text = "This text will be strikethrough"
result = format_strikethrough(text)
print(f"Strikethrough: {result}")

# Example 2: Add a monospace/code formatter using Unicode


def format_monospace(text: str) -> str:
    """
    Format text as monospace using Unicode Mathematical Monospace characters.
    """
    MONOSPACE_MAP = {
        **{chr(ord('A') + i): chr(0x1D670 + i) for i in range(26)},
        **{chr(ord('a') + i): chr(0x1D68A + i) for i in range(26)},
        **{chr(ord('0') + i): chr(0x1D7F6 + i) for i in range(10)},
    }
    return ''.join(MONOSPACE_MAP.get(char, char) for char in text)


add_custom_formatter('monospace', format_monospace)

# Test it
code = "def main():"
result = format_monospace(code)
print(f"Monospace: {result}")

# Example 3: You can also create combined formatters


def format_bold_italic(text: str) -> str:
    """
    Combined bold and italic using Unicode Mathematical Bold Italic characters.
    """
    BOLD_ITALIC_MAP = {
        **{chr(ord('A') + i): chr(0x1D468 + i) for i in range(26)},
        **{chr(ord('a') + i): chr(0x1D482 + i) for i in range(26)},
    }
    return ''.join(BOLD_ITALIC_MAP.get(char, char) for char in text)


add_custom_formatter('bold_italic', format_bold_italic)

# To use custom patterns in markdown processing, you would do:
# custom_text = process_markdown_pattern("Some ~~code~~ here", r'~~(.+?)~~', 'strikethrough')

print("\n--- Extension Examples ---")
print("Original formatters still work:")
print(convert_markdown_to_linkedin("This is **bold** and *italic*"))

print("\nCustom formatters added:")
print(f"Strikethrough: {format_strikethrough('strikethrough')}")
print(f"Monospace: {format_monospace('Code123')}")
print(f"Bold+Italic: {format_bold_italic('BoldItalic')}")

print("\n✓ Extensibility demonstrated! Add your own formatters easily.")
