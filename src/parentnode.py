from htmlnode import HTMLNode


class ParentNode(HTMLNode):
    def __init__(self, tag : str, children : list[HTMLNode], props : dict[str, str] = None ):
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("ParentNode missing tag")
        if self.children is None:
            raise ValueError("ParentNode missing children")
        result = "<"+self.tag
        result += self.props_to_html()
        result += ">"
        for c in self.children:
            result += c.to_html()
        result += "</"+self.tag+">"
        return result

    def __repr__(self):
        return f"ParentNode({self.tag}, {self.children}, {self.props})"
        


