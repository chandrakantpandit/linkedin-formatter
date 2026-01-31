#!/usr/bin/env python3
"""
LinkedIn Text Formatter - CLI Interface

A command-line tool to convert Markdown-style text formatting to 
LinkedIn-compatible Unicode characters.

Usage:
    python linkedin_format.py [FILE]
    echo "text" | python linkedin_format.py
    python linkedin_format.py "direct text"
"""

import sys
import argparse
from pathlib import Path

try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False
    print("Warning: pyperclip not installed. Clipboard feature disabled.", file=sys.stderr)
    print("Install with: pip install pyperclip", file=sys.stderr)

from formatter import convert_markdown_to_linkedin


def read_input(args) -> str:
    """
    Read input from various sources (stdin, file, or direct argument).

    Args:
        args: Parsed command-line arguments

    Returns:
        Input text to process
    """
    # Case 1: Check if positional argument is a file first
    if args.input:
        input_path = Path(args.input)
        if input_path.exists() and input_path.is_file():
            # It's a file - read from it
            try:
                with open(input_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except Exception as e:
                print(f"Error reading file: {e}", file=sys.stderr)
                sys.exit(1)
        else:
            # Not a file - treat as direct text
            return args.input

    # Case 2: stdin (piped input)
    if not sys.stdin.isatty():
        return sys.stdin.read()

    # No input provided
    print("Error: No input provided.", file=sys.stderr)
    print("Use: python linkedin_format.py 'text' or pipe input", file=sys.stderr)
    sys.exit(1)


def copy_to_clipboard(text: str) -> bool:
    """
    Copy formatted text to clipboard.

    Args:
        text: Text to copy

    Returns:
        True if successful, False otherwise
    """
    if not CLIPBOARD_AVAILABLE:
        return False

    try:
        pyperclip.copy(text)
        return True
    except Exception as e:
        print(f"Warning: Could not copy to clipboard: {e}", file=sys.stderr)
        return False


def format_and_output(input_text: str, args) -> None:
    """
    Process input text and handle output.

    Args:
        input_text: Raw input text with Markdown formatting
        args: Parsed command-line arguments
    """
    # Convert the text
    formatted_text = convert_markdown_to_linkedin(input_text)

    # Print to stdout
    print(formatted_text)

    # Copy to clipboard if enabled
    if not args.no_clipboard:
        if copy_to_clipboard(formatted_text):
            print("\n✓ Formatted text copied to clipboard!", file=sys.stderr)
            print("  Paste it directly into LinkedIn!", file=sys.stderr)
        else:
            print("\n✗ Clipboard copy failed. Text printed above.", file=sys.stderr)

    # Show statistics if verbose
    if args.verbose:
        print(f"\n--- Statistics ---", file=sys.stderr)
        print(f"Input length:  {len(input_text)} chars", file=sys.stderr)
        print(f"Output length: {len(formatted_text)} chars", file=sys.stderr)
        print(
            f"Bold patterns:   {input_text.count('**') // 2}", file=sys.stderr)
        print(
            f"Italic patterns: {input_text.count('*') - input_text.count('**') * 2 + input_text.count('_') // 2}", file=sys.stderr)


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Convert Markdown formatting to LinkedIn-compatible Unicode',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s "This is **bold** and *italic*"
  %(prog)s post.txt
  echo "**Hello** LinkedIn!" | %(prog)s
  cat mypost.txt | %(prog)s --no-clipboard

Formatting:
  **text**  → Bold text
  *text*    → Italic text
  _text_    → Italic text (alternative)

The formatted text is automatically copied to your clipboard (unless --no-clipboard is used).
Simply paste into LinkedIn!
        """
    )

    # Input source (file or text)
    parser.add_argument(
        'input',
        nargs='?',
        help='Text to format or path to file (if not provided, reads from stdin)'
    )

    # Options
    parser.add_argument(
        '--no-clipboard',
        action='store_true',
        help='Do not copy to clipboard (only print to stdout)'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Show detailed statistics'
    )
    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )

    args = parser.parse_args()

    # Read input from appropriate source
    try:
        input_text = read_input(args)
    except KeyboardInterrupt:
        print("\nInterrupted by user.", file=sys.stderr)
        sys.exit(130)

    # Process and output
    try:
        format_and_output(input_text, args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        if args.verbose:
            import traceback
            traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
