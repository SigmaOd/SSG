import unittest

from block import BlockType, block_to_block_type


class BlockTests(unittest.TestCase):

    def test_heading1_true(self):
        block ="## Heading 1"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.HEADING)

#     def test_heading1_multiline(self):
#         block ="""## Heading 1
# some text
#         """
#         block_type = block_to_block_type(block=)
#         self.assertFalse(block_type, BlockType.HEADING)

    def test_heading2_true(self):
        block ="### Heading 1"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.HEADING)


    def test_heading6_true(self):
        block ="###### Heading 1"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.HEADING)


    def test_heading_false_1(self):
        block ="###Heading 1"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_paragraph(self):
        block ="SomeText hdhjd"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)


    def test_code_block(self):
        block ="""```
this is code
```"""
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.CODE_BLOCK)


def test_block_to_block_types(self):
    block = "# heading"
    self.assertEqual(block_to_block_type(block), BlockType.HEADING)
    block = "```\ncode\n```"
    self.assertEqual(block_to_block_type(block), BlockType.CODE_BLOCK)
    block = "> quote\n> more quote"
    self.assertEqual(block_to_block_type(block), BlockType.QUOTE_BLOCK)
    block = "- list\n- items"
    self.assertEqual(block_to_block_type(block), BlockType.UNORDERED_LIST)
    block = "1. list\n2. items"
    self.assertEqual(block_to_block_type(block), BlockType.ORDERED_LIST)
    block = "paragraph"
    self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

#     def test_quoteblock(self):
#         block ="""> testquote
# > also a testquote"""
#         block_type = block_to_block_type(block)
#         self.assertEqual(block_type, BlockType.QUOTE_BLOCK)

#     def test_code_unordered_list(self):
#         block ="""- this is an unordered list with
# - multiple
# - items"""
#         block_type = block_to_block_type(block)
#         self.assertEqual(block_type, BlockType.UNORDERED_LIST)

#     def test_code_ordered_list(self):
#         block ="""1. this is an ordered list with
# 2. multiple
# 3. items"""
#         block_type = block_to_block_type(block)
#         self.assertEqual(block_type, BlockType.ORDERED_LIST)
