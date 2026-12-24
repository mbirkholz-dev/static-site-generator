from enum import Enum

class TextType(Enum):
    PLAIN = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text : str, text_type : TextType, url : str = None):
        self.text = text
        self.text_type = text_type
        if self.text_type == TextType.LINK:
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
        


