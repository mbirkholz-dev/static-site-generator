import unittest
from extract import extract_markdown_images, extract_markdown_links

class TestExtract(unittest.TestCase):
    def test_extract_images_none(self):
        result = extract_markdown_images("Some sample text")
        self.assertEqual(len(result), 0)

    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_images_two(self):
        result = extract_markdown_images(
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)")
        expected_result = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertEqual(result, expected_result)

    def test_extract_links_none(self):
        result = extract_markdown_links("Some sample text")
        self.assertEqual(len(result), 0)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links(
            "This is a link to [youtube](https://youtube.com)"
        )
        self.assertListEqual([("youtube", "https://youtube.com")], matches)

    def test_extract_links_two(self):
        result = extract_markdown_links(
            "This is text with a [rick roll](https://i.imgur.com/aKaOqIh.gif) and [obi wan](https://i.imgur.com/fJRm4Vk.jpeg)")
        expected_result = [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")]
        self.assertEqual(result, expected_result)

    def test_extract_links_not_images(self):
        result = extract_markdown_links(
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)")
        expected_result = []
        self.assertEqual(result, expected_result)

if __name__ == "__main__":
    unittest.main()
