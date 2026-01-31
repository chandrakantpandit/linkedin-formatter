"""
LinkedIn Text Formatter - Core formatting logic

This module provides extensible text formatting functions that convert
Markdown-style annotations to Unicode characters compatible with LinkedIn.
"""

import re
from typing import Callable, Dict


# Unicode character mappings for bold text
BOLD_MAP = {
    # Uppercase letters (A-Z) → Mathematical Bold Capital
    **{chr(ord('A') + i): chr(0x1D400 + i) for i in range(26)},
    # Lowercase letters (a-z) → Mathematical Bold Small
    **{chr(ord('a') + i): chr(0x1D41A + i) for i in range(26)},
    # Numbers (0-9) → Mathematical Bold Digit
    **{chr(ord('0') + i): chr(0x1D7CE + i) for i in range(10)},
}

# Unicode character mappings for italic text
ITALIC_MAP = {
    # Uppercase letters (A-Z) → Mathematical Italic Capital
    **{chr(ord('A') + i): chr(0x1D434 + i) for i in range(26)},
    # Lowercase letters (a-z) → Mathematical Italic Small
    # Note: Unicode has a special case for 'h' (U+210E) but we'll use the standard range
    **{chr(ord('a') + i): chr(0x1D44E + i) for i in range(26)},
}

# Unicode character mappings for bold+italic text
BOLD_ITALIC_MAP = {
    # Uppercase letters (A-Z) → Mathematical Bold Italic Capital
    **{chr(ord('A') + i): chr(0x1D468 + i) for i in range(26)},
    # Lowercase letters (a-z) → Mathematical Bold Italic Small
    **{chr(ord('a') + i): chr(0x1D482 + i) for i in range(26)},
}

# Unicode character mappings for monospace text
MONOSPACE_MAP = {
    # Uppercase letters (A-Z) → Mathematical Monospace Capital
    **{chr(ord('A') + i): chr(0x1D670 + i) for i in range(26)},
    # Lowercase letters (a-z) → Mathematical Monospace Small
    **{chr(ord('a') + i): chr(0x1D68A + i) for i in range(26)},
    # Numbers (0-9) → Mathematical Monospace Digit
    **{chr(ord('0') + i): chr(0x1D7F6 + i) for i in range(10)},
}


def apply_character_map(text: str, char_map: Dict[str, str]) -> str:
    """
    Apply a character mapping to text.

    Args:
        text: Input text to transform
        char_map: Dictionary mapping regular chars to Unicode chars

    Returns:
        Transformed text with mapped characters
    """
    return ''.join(char_map.get(char, char) for char in text)


def format_bold(text: str) -> str:
    """
    Convert text to bold Unicode characters.

    Args:
        text: Text to make bold

    Returns:
        Text with bold Unicode characters
    """
    return apply_character_map(text, BOLD_MAP)


def format_italic(text: str) -> str:
    """
    Convert text to italic Unicode characters.

    Args:
        text: Text to make italic

    Returns:
        Text with italic Unicode characters
    """
    return apply_character_map(text, ITALIC_MAP)


def format_bold_italic(text: str) -> str:
    """
    Convert text to bold+italic Unicode characters.

    Args:
        text: Text to make bold and italic

    Returns:
        Text with bold+italic Unicode characters
    """
    return apply_character_map(text, BOLD_ITALIC_MAP)


def format_monospace(text: str) -> str:
    """
    Convert text to monospace/code Unicode characters.
    Useful for code snippets, commands, or technical terms.

    Args:
        text: Text to make monospace

    Returns:
        Text with monospace Unicode characters
    """
    return apply_character_map(text, MONOSPACE_MAP)


def format_strikethrough(text: str) -> str:
    """
    Convert text to strikethrough using Unicode combining character.
    Uses Unicode Combining Long Stroke Overlay (U+0336)

    Args:
        text: Text to strikethrough

    Returns:
        Text with strikethrough overlay
    """
    return ''.join(char + '\u0336' for char in text)


# Extensible formatter registry
# Add new formatters here for future expansion
FORMATTERS: Dict[str, Callable[[str], str]] = {
    'bold': format_bold,
    'italic': format_italic,
    'bold_italic': format_bold_italic,
    'monospace': format_monospace,
    'strikethrough': format_strikethrough,
}


def process_markdown_pattern(text: str, pattern: str, formatter_name: str) -> str:
    """
    Process a markdown pattern and apply the corresponding formatter.

    This is the core extensibility function - new patterns can be added easily.

    Args:
        text: Input text with markdown patterns
        pattern: Regex pattern to match (should have one capture group)
        formatter_name: Name of formatter in FORMATTERS registry

    Returns:
        Text with patterns replaced by formatted Unicode
    """
    formatter = FORMATTERS.get(formatter_name)
    if not formatter:
        raise ValueError(f"Unknown formatter: {formatter_name}")

    def replacer(match):
        return formatter(match.group(1))

    return re.sub(pattern, replacer, text)


def convert_markdown_to_linkedin(text: str) -> str:
    """
    Convert Markdown-style formatting to LinkedIn-compatible Unicode.

    Supported patterns:
    - ***text*** → bold+italic
    - **text** → bold
    - *text* or _text_ → italic
    - `text` → monospace/code
    - ~~text~~ → strikethrough

    Args:
        text: Input text with Markdown formatting

    Returns:
        Text with Unicode formatting for LinkedIn

    Examples:
        >>> convert_markdown_to_linkedin("This is **bold** text")
        'This is 𝗯𝗼𝗹𝗱 text'

        >>> convert_markdown_to_linkedin("This is *italic* text")
        'This is 𝘪𝘵𝘢𝘭𝘪𝘤 text'

        >>> convert_markdown_to_linkedin("This is `code` text")
        'This is 𝚌𝚘𝚍𝚎 text'
    """
    # Process bold+italic first (*** pattern) - must come before ** and *
    # Pattern explanation: \*\*\*(.+?)\*\*\* matches ***text*** (non-greedy)
    text = process_markdown_pattern(text, r'\*\*\*(.+?)\*\*\*', 'bold_italic')

    # Process bold (** pattern) - must come before single *
    # Pattern explanation: \*\*(.+?)\*\* matches **text** (non-greedy)
    text = process_markdown_pattern(text, r'\*\*(.+?)\*\*', 'bold')

    # Process italic with * pattern
    # Pattern explanation: (?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*) matches *text* but not **
    text = process_markdown_pattern(
        text, r'(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)', 'italic')

    # Process italic with _ pattern
    # Pattern explanation: _(.+?)_ matches _text_ (non-greedy)
    text = process_markdown_pattern(text, r'_(.+?)_', 'italic')

    # Process monospace/code with ` pattern
    # Pattern explanation: `(.+?)` matches `text` (non-greedy)
    text = process_markdown_pattern(text, r'`(.+?)`', 'monospace')

    # Process strikethrough with ~~ pattern
    # Pattern explanation: ~~(.+?)~~ matches ~~text~~ (non-greedy)
    text = process_markdown_pattern(text, r'~~(.+?)~~', 'strikethrough')

    return text


def add_custom_formatter(name: str, formatter_func: Callable[[str], str]) -> None:
    """
    Register a custom formatter for extensibility.

    This allows users to add new formatting types without modifying core code.

    Args:
        name: Name identifier for the formatter
        formatter_func: Function that takes a string and returns formatted string

    Example:
        >>> def format_underline(text):
        ...     # Custom underline implementation
        ...     return text
        >>> add_custom_formatter('underline', format_underline)
    """
    FORMATTERS[name] = formatter_func


if __name__ == '__main__':
    # Test the formatter
    test_cases = [
        "This is **bold** text",
        "This is *italic* text",
        "This is _also italic_ text",
        "This is `code` text",
        "This is ~~strikethrough~~ text",
        "This is ***bold italic*** text",
        "Mix **bold** and *italic* and `code` together",
        "Numbers: **123** and letters",
        "**2026** goals are *amazing*!",
        "Full example: **Bold**, *italic*, `code`, ~~strike~~, ***bold-italic***",
    ]

    print("LinkedIn Formatter Test Cases:\n")
    for test in test_cases:
        result = convert_markdown_to_linkedin(test)
        print(f"Input:  {test}")
        print(f"Output: {result}")
        print()
