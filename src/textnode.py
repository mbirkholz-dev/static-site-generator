from enum import Enum
from leafnode import LeafNode

class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text : str, text_type : TextType, url : str = None):
        self.text = text
        self.text_type = text_type
        if self.text_type == TextType.LINK or self.text_type == TextType.IMAGE:
            self.url = url
        else:
            self.url = None


    def __eq__(self, other : "TextNode"):
        if self.text == other.text and \
           self.text_type == other.text_type and \
           self.url == other.url:
            return True
        return False

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
        
def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    match text_node.text_type:
        case TextType.TEXT:
            newNode = LeafNode(None, text_node.text)
        case TextType.BOLD:
            newNode = LeafNode("b", text_node.text)
        case TextType.ITALIC:
            newNode = LeafNode("i", text_node.text)
        case TextType.CODE:
            newNode = LeafNode("code", text_node.text)
        case TextType.LINK:
            newNode = LeafNode("a", text_node.text, {"href": f"{text_node.url}"})
        case TextType.IMAGE:
            newNode = LeafNode("img", None, {"src": f"{text_node.url}", "alt": f"{text_node.text}"})
        case _:
            raise Exception("Unkown type!")
    return newNode


