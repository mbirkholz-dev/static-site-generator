from htmlnode import HTMLNode


class LeafNode(HTMLNode):
    def __init__(self, tag : str = None, value : str = None, props : dict[str, str] = None ):
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError()
        if self.tag is None:
            return self.value
        result = "<"+self.tag
        result += self.props_to_html()
        result += ">"+self.value+"</"+self.tag+">"
        return result

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"
        


