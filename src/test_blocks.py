import unittest
from blocks import markdown_to_blocks, block_to_block_type, BlockType

class TestBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_spacing(self):
        md = """
This is **bolded** paragraph


  This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line  





     - This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_block_is_paragraph(self):
        block1 = """
This is a paragraph.
There is content
here.
        """
        block_type = block_to_block_type(block1)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_is_heading(self):
        block1 = "# Heading"
        block2 = "## Another Heading"
        block3 = "###### Yet Another Heading"
        block_type = block_to_block_type(block1)
        self.assertEqual(block_type, BlockType.HEADING)
        block_type = block_to_block_type(block2)
        self.assertEqual(block_type, BlockType.HEADING)
        block_type = block_to_block_type(block3)
        self.assertEqual(block_type, BlockType.HEADING)

    def test_block_is_not_heading(self):
        block = "####### Too Many for a Heading"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_block_is_code(self):
        block1 = """
```
#include <stdio.h>

int main(int argc, char **argv)
{
    printf("Hello, world!");
    return 0;
}
```"""
        block_type = block_to_block_type(block1)
        self.assertEqual(block_type, BlockType.CODE)

    def test_block_is_quote(self):
        block1 = """
> To be or
> not to be,
> that is the quetion.
"""
        block2 = """
>To be or
>not to be,
>that is the quetion.
"""
        block_type = block_to_block_type(block1)
        self.assertEqual(block_type, BlockType.QUOTE)
        block_type = block_to_block_type(block2)
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_block_is_unordered_list(self):
        block1 = """
- Thing1
- Thing2
- Thing3
"""
        block_type = block_to_block_type(block1)
        self.assertEqual(block_type, BlockType.UL)

    def test_block_is_ordered_list(self):
        block1 = """
1. Thing1
2. Thing2
3. Thing3
"""
        block_type = block_to_block_type(block1)
        self.assertEqual(block_type, BlockType.OL)

if __name__ == "__main__":
    unittest.main()
