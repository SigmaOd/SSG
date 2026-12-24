import re

from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE_BLOCK = "code_block"
    QUOTE_BLOCK = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


# Headers: ^(#{1,6})\s+(.+)$

# Bold text: \*\*(.+?)\*\*|__(.+?)__

# Italic text: \*(.+?)\*|_(.+?)_

# Strikethrough: ~~(.+?)~~

# Inline code: `(.+?)`

# Unordered list: ^\s*[-+*]\s+(.+)$

# Ordered list: ^\s*\d+\.\s+(.+)$

# Blockquote: ^>\s*(.+)$

# Code block: ^```(?:\s*(\w+))?([\s\S]*?)^```$

# Links: \[(.*?)\]\((.*?)\s?(?:"(.*?)")?\)

# Images: !\[(.*?)\]\((.*?)\s?(?:"(.*?)")?\)

block_type_regexes = {
    "heading": r"^(#{1,6})\s+(.+)$",
    "code_block": r"```[a-z]*\n[\s\S]*?\n```",
    "quote_block": r"^>+\s?(.+)$",
    "unordered_list":r"/^(\s*)(\d+\.\s+)(.*)/gm",
    "ordered_list": r"^\s*\d+\.\s+(.+)$",
}
def block_to_block_type(block:str)->BlockType:

    if re.fullmatch(block_type_regexes["heading"],block):
        return BlockType.HEADING
    if re.fullmatch(block_type_regexes["code_block"],block):
        return BlockType.CODE_BLOCK
    lines = block.split("\n")


    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE_BLOCK
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH
    # if re.fullmatch(block_type_regexes["quote_block"],block):
    #     return BlockType.QUOTE_BLOCK
    # if re.fullmatch(block_type_regexes["ordered_list"],block):
    #     return BlockType.ORDERED_LIST
    # if re.fullmatch(block_type_regexes["unordered_list"],block):
    #     return BlockType.UNORDERED_LIST
    # else:
    #     return BlockType.PARAGRAPH
