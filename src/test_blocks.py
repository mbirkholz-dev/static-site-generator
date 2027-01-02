import unittest
from blocks import markdown_to_blocks, block_to_block_type, BlockType, markdown_to_html_node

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

    def test_md_to_html_empty_node(self):
        md = """
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div></div>"
        )

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_blockquotes(self):
        md = """
>This is a **bolded** word in
> a blockquote
>
>There should be an empty line above this one.

> This is another blockquote with
> slightly different formatting
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>This is a <b>bolded</b> word in\na blockquote\n\nThere should be an empty line above this one.</blockquote><blockquote>This is another blockquote with\nslightly different formatting</blockquote></div>",
        )

    def test_heading(self):
        md = """
# This should be h1

### This _should_ **be** h3

###### This should be h6
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>This should be h1</h1><h3>This <i>should</i> <b>be</b> h3</h3><h6>This should be h6</h6></div>"
        )

    def test_ol(self):
        md = """
1. First
2. Second
3. Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>First</li><li>Second</li><li>Third</li></ol></div>"
        )

    def test_ul(self):
        md = """
- First
- Second
- Third
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>First</li><li>Second</li><li>Third</li></ul></div>"
        )

if __name__ == "__main__":
    unittest.main()
