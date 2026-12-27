import unittest
from textnode import TextNode, TextType
from split_nodes_delimiter import split_nodes_delimiter, find_delimiters

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_find_delimiters_invalid(self):
        result = find_delimiters("Some sample **text**.", "")
        self.assertEqual(len(result), 0)

    def test_find_delimiters_none(self):
        result = find_delimiters("Some sample **text**.", "_")
        self.assertEqual(len(result), 0)

    def test_find_delimiters_1(self):
        result = find_delimiters("Some sample **text.", "**")
        self.assertEqual(result, [12])

    def test_find_delimiters_2(self):
        result = find_delimiters("Some sample **text**.", "**")
        self.assertEqual(result, [12, 18])

    def test_find_delimiters_3(self):
        result = find_delimiters("Some sample **text**", "**")
        self.assertEqual(result, [12, 18])

    def test_find_delimiters_4(self):
        result = find_delimiters("_Some sample **text**", "_")
        self.assertEqual(result, [0])

    def test_find_delimiters_5(self):
        result = find_delimiters("", "_")
        self.assertEqual(result, [])

    def test_find_delimiters_6(self):
        result = find_delimiters("_", "**")
        self.assertEqual(result, [])

    def test_convert_1(self):
        nodes = []
        nodes.append(TextNode("This is a bold node", TextType.BOLD))
        nodes.append(TextNode("This is an italic node", TextType.ITALIC))
        nodes.append(TextNode("This is a code node", TextType.CODE))
        nodes.append(TextNode("This is a link node", TextType.LINK, "https://boot.dev"))
        nodes.append(TextNode("This is an image node", TextType.IMAGE, "icanhazcheeseburger.png"))
        expected_nodes = nodes
        nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        self.assertEqual(nodes, expected_nodes)

    def test_convert_2(self):
        nodes = []
        nodes.append(TextNode("This is a text node", TextType.TEXT))
        expected_nodes = nodes
        nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
        self.assertEqual(nodes, expected_nodes)


    def test_convert_3(self):
        nodes = []
        nodes.append(TextNode("This is a **text** node", TextType.TEXT))
        converted_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        converted_nodes = split_nodes_delimiter(converted_nodes, "_", TextType.ITALIC)
        converted_nodes = split_nodes_delimiter(converted_nodes, "`", TextType.CODE)

        expected_nodes = []
        expected_nodes.append(TextNode("This is a ", TextType.TEXT))
        expected_nodes.append(TextNode("text", TextType.BOLD))
        expected_nodes.append(TextNode(" node", TextType.TEXT))

        self.assertEqual(converted_nodes, expected_nodes)

    def test_convert_4(self):
        nodes = []
        nodes.append(TextNode("This is a _text_ node", TextType.TEXT))
        converted_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        converted_nodes = split_nodes_delimiter(converted_nodes, "_", TextType.ITALIC)
        converted_nodes = split_nodes_delimiter(converted_nodes, "`", TextType.CODE)

        expected_nodes = []
        expected_nodes.append(TextNode("This is a ", TextType.TEXT))
        expected_nodes.append(TextNode("text", TextType.ITALIC))
        expected_nodes.append(TextNode(" node", TextType.TEXT))

        self.assertEqual(converted_nodes, expected_nodes)

    def test_convert_5(self):
        nodes = []
        nodes.append(TextNode("This is a `text` node", TextType.TEXT))
        converted_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        converted_nodes = split_nodes_delimiter(converted_nodes, "_", TextType.ITALIC)
        converted_nodes = split_nodes_delimiter(converted_nodes, "`", TextType.CODE)

        expected_nodes = []
        expected_nodes.append(TextNode("This is a ", TextType.TEXT))
        expected_nodes.append(TextNode("text", TextType.CODE))
        expected_nodes.append(TextNode(" node", TextType.TEXT))

        self.assertEqual(converted_nodes, expected_nodes)

    def test_convert_nonmatching(self):
        nodes = []
        nodes.append(TextNode("This is a **text node", TextType.TEXT))
        with self.assertRaises(Exception):
            converted_nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)

    def test_convert_nested(self):
        # Note: Nesting not supported so it should only convert to first type seen
        nodes = []
        nodes.append(TextNode("This is an **example `text` node**", TextType.TEXT))
        nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
        nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
        nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)

        expected_nodes = []
        expected_nodes.append(TextNode("This is an ", TextType.TEXT))
        expected_nodes.append(TextNode("example `text` node", TextType.BOLD))

        self.assertEqual(nodes, expected_nodes)

    def test_convert_nested_exception(self):
        # Note: Nesting not supported so it should only convert to first type seen
        #       The order can result in an exception
        nodes = []
        nodes.append(TextNode("This is an **example `text` node**", TextType.TEXT))
        with self.assertRaises(Exception):
            nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
            nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
            nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)

if __name__ == "__main__":
    unittest.main()
