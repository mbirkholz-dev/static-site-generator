from enum import Enum


class HTMLNode:
    def __init__(self, tag : str = None, value : str = None, children : list["HTMLNode"] = None, props : dict[str, str] = None ):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self) -> str:
        raise NotImplementedError()

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        result = ""
        for k in self.props:
            result = result+" "+k+'="'+self.props[k]+'"'
        return result

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"
        


