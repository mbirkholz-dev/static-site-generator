import unittest
from htmlnode import HTMLNode

class TestHTMLNode(unittest.TestCase):
    def test_to_html_not_implemented(self):
        node = HTMLNode("a", None, None, None)
        with self.assertRaises(NotImplementedError):
            node.to_html()

    def test_props_to_html_none(self):
        node = HTMLNode("a", None, None, None)
        result = node.props_to_html()
        self.assertEqual(result, "")

    def test_props_to_html_empty(self):
        node = HTMLNode("a", None, None, {})
        result = node.props_to_html()
        self.assertEqual(result, "")

    def test_props_to_html_1(self):
        node = HTMLNode("a", None, None, {"href" : "https://www.google.com"})
        result = node.props_to_html()
        self.assertEqual(result, ' href="https://www.google.com"')

    def test_props_to_html_2(self):
        node = HTMLNode("a", None, None, {"href" : "https://www.google.com", "target": "_blank"})
        result = node.props_to_html()
        self.assertEqual(result, ' href="https://www.google.com" target="_blank"')
        

if __name__ == "__main__":
    unittest.main()
