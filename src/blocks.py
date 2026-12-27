from textnode import TextNode, TextType
from extract import extract_markdown_images, extract_markdown_links

def markdown_to_blocks(text: str) -> list[str]:
    blocks = text.split("\n\n")
    blocks = [x.strip() for x in blocks]
    result = []
    for b in blocks:
        if len(b) > 0:
            result.append(b)
    return result
