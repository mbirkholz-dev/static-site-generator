import unittest
from htmlnode import HTMLNode
from leafnode import LeafNode

class TestLeafNode(unittest.TestCase):
    def test_value_error(self):
        node = LeafNode("p", None, None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_no_tag(self):
        node = LeafNode(None, "This is raw text.", None)
        result = node.to_html()
        self.assertEqual(result, "This is raw text.")

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Link to Google", props = {"href" : "https://www.google.com"})
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Link to Google</a>')

        

if __name__ == "__main__":
    unittest.main()
