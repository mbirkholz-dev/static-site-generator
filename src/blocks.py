import re
from enum import Enum

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UL = "unordered_list"
    OL = "ordered_list"

def block_to_block_type(block_text: str) -> BlockType:
    # Look for headings - match group 0 is 1-6 # characters and group 1 is text
    matches = re.findall(r"^(#{1,6}) (.*)$", block_text)
    if len(matches) > 0:
        return BlockType.HEADING

    lines = block_text.split("\n")
    clean_lines = []
    for l in lines:
        if len(l)>0:
            clean_lines.append(l)
    lines = clean_lines

    # Look for code block
    if len(lines) >= 2 and lines[0] == "```" and lines[-1] == "```":
        return BlockType.CODE


    # Look for quote block
    is_quote = True
    for l in lines:
        if len(l) == 0:
            is_quote = False
            break
        if l[0] != ">":
            is_quote = False
            break
    if is_quote:
        return BlockType.QUOTE

    # Look for unordered list block
    is_ul = True
    for l in lines:
        if len(l) < 2:
            is_ul = False
            break
        if l[0:2] != "- ":
            is_ul = False
            break
    if is_ul:
        return BlockType.UL

    # Look for ordered list block
    is_ol = True
    for i in range(0, len(lines)):
        cur_item = f"{i+1}."
        if len(lines[i]) < len(cur_item):
            is_ol = False
            break
        if lines[i][0:len(cur_item)] != cur_item:
            is_ol = False
            break
    if is_ol:
        return BlockType.OL

    # Otherwise, normal paragraph
    return BlockType.PARAGRAPH

    

def markdown_to_blocks(text: str) -> list[str]:
    blocks = text.split("\n\n")
    blocks = [x.strip() for x in blocks]
    result = []
    for b in blocks:
        if len(b) > 0:
            result.append(b)
    return result
