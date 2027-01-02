import re
from enum import Enum
from htmlnode import HTMLNode
from parentnode import ParentNode
from leafnode import LeafNode
from split_nodes import text_to_textnodes
from textnode import text_node_to_html_node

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

def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    children = [text_node_to_html_node(x) for x in text_nodes]
    return children

def block_paragraph_to_html(markdown: str) -> HTMLNode:
    newlines_removed = markdown.replace("\n", " ")
    children = text_to_children(newlines_removed)
    top_node = ParentNode("p", children)
    return top_node

def block_code_to_html(markdown: str) -> HTMLNode:
    lines = markdown.split("\n")
    clean_lines = [l for l in lines if l]
    extracted_codetext = "\n".join([l for l in clean_lines[1:-1]])+"\n"
    code_node = LeafNode("code", extracted_codetext)
    pre_node = ParentNode("pre", [code_node])
    return pre_node

def block_heading_to_html(markdown: str) -> HTMLNode:
    # Extract heading info - match group 0 is 1-6 # characters and group 1 is text
    matches = re.findall(r"^(#{1,6}) (.*)$", markdown)

    level = len(matches[0][0])
    if level < 1 or level > 6:
        raise Exception("Invalid header format")

    children = text_to_children(matches[0][1])
    top_node = ParentNode(f"h{level}", children)
    return top_node

def block_quote_to_html(markdown: str) -> HTMLNode:
    lines = markdown.split("\n")
    clean_lines = []
    for l in lines:
        if len(l) >= 2 and l[0:2] == "> ":
            clean_lines.append(l[2:])
        else:
            clean_lines.append(l[1:])
    quote_text = "\n".join(clean_lines)
    children = text_to_children(quote_text)
    top_node = ParentNode("blockquote", children)
    return top_node

def block_ul_to_html(markdown: str) -> HTMLNode:
    lines = markdown.split("\n")
    items = [text_to_children(l[2:]) for l in lines]
    children = [ParentNode("li", i) for i in items]
    top_node = ParentNode("ul", children)
    return top_node

def block_ol_to_html(markdown: str) -> HTMLNode:
    lines = markdown.split("\n")

    items = []
    for l in lines:
        items.append(re.sub(r"^[0-9]+\. ", "", l))

    formatted_items = [text_to_children(i) for i in items]

    children = [ParentNode("li", i) for i in formatted_items]
    top_node = ParentNode("ol", children)
    return top_node


def markdown_to_html_node(markdown: str) -> HTMLNode:
    blocks = markdown_to_blocks(markdown)

    # List of child nodes just under the root node
    children = []

    for b in blocks:
        block_type = block_to_block_type(b)
        match block_type:
            case BlockType.PARAGRAPH:
                children.append(block_paragraph_to_html(b))
            case BlockType.HEADING:
                children.append(block_heading_to_html(b))
            case BlockType.CODE:
                children.append(block_code_to_html(b))
            case BlockType.QUOTE:
                children.append(block_quote_to_html(b))
            case BlockType.UL:
                children.append(block_ul_to_html(b))
            case BlockType.OL:
                children.append(block_ol_to_html(b))
            case _:
                raise Exception("Unrecognized markdown block type!")

    root = ParentNode("div", children)
    return root

