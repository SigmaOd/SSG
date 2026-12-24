import unittest
# import inspect

from textnode import TextNode, TextType
from process_nodes import split_nodes_delimiter, extract_markdown_images, extract_markdown_links


class TestNodeProcessing(unittest.TestCase):
    def test_single_node_code_delimiter(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        correct_new_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, correct_new_nodes)

    def test_delim_bold_double(self):
        node = TextNode(
            "This is text with a **bolded** word and **another**", TextType.TEXT
        )
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded", TextType.BOLD),
                TextNode(" word and ", TextType.TEXT),
                TextNode("another", TextType.BOLD),
            ],
            new_nodes,
        )
    def test_delim_bold_multiword(self):
        node = TextNode(
            "This is text with a **bolded word** and **another**", TextType.TEXT
        )
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertListEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded word", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("another", TextType.BOLD),
            ],
            new_nodes,
        )

    def test_single_node_code_delimiter_wrong_format(self):
        node = TextNode("This is text with a `code block word", TextType.TEXT)
        with self.assertRaises(ValueError) as cm:
            split_nodes_delimiter([node], "`", TextType.LINK)
        self.assertEqual(str(cm.exception), "Error: Invalid Markdown syntax. check your formatting.")


    def test_delim_bold_and_italic(self):
        node = TextNode("**bold** and _italic_", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
        self.assertListEqual(
            [
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
            ],
            new_nodes,
        )


    def test_multiple_nodes_code_delimiter(self):
        node1 = TextNode("This is text with a `code block` word", TextType.TEXT)
        node2 = TextNode("This is text with a `code block` word", TextType.TEXT)
        node3 = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node1, node2, node3], "`", TextType.CODE)
        correct_new_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, correct_new_nodes)


    def test_single_node_italic_delimiter(self):
        node = TextNode("This is text with a _italic format_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        correct_new_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic format", TextType.ITALIC),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, correct_new_nodes)

    def test_multiple_nodes_italic_delimiter(self):
        node = TextNode("This is text with a _italic format_ word", TextType.TEXT)
        node2 = TextNode("This is text with a _italic format_ word", TextType.TEXT)
        node3 = TextNode("This is text with a _italic format_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node, node2, node3], "_", TextType.ITALIC)
        correct_new_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic format", TextType.ITALIC),
            TextNode(" word", TextType.TEXT),
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic format", TextType.ITALIC),
            TextNode(" word", TextType.TEXT),
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("italic format", TextType.ITALIC),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, correct_new_nodes)


    def test_single_node_bold_delimiter(self):
        node = TextNode("This is text with a **bold** word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        correct_new_nodes = [
            TextNode("This is text with a ", TextType.TEXT),
            TextNode("bold", TextType.BOLD),
            TextNode(" word", TextType.TEXT),
        ]
        self.assertEqual(new_nodes, correct_new_nodes)

    def test_single_node_link_delimiter(self):
        node = TextNode("This is text with a [link] word", TextType.TEXT)
        with self.assertRaises(TypeError) as cm:
            split_nodes_delimiter([node], "[", TextType.LINK)
        self.assertEqual(str(cm.exception), "Error, can only split on bold, italic or code markers for now")





class TestExtractLinksAndImages(unittest.TestCase):

        # def test_extract_image_only(self):
        #    text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        #    result = extract_markdown_images(text)
        #    self.assertListEqual(
        #        [("rick roll", "https://i.imgur.com/aKaOqIh.gif"), ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg")],
        #         result,
        #     )


        def test_extract_markdown_images(self):
            matches = extract_markdown_images(
                "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
            )
            self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

        def test_extract_markdown_links(self):
            matches = extract_markdown_links(
                "This is text with a [link](https://boot.dev) and [another link](https://wikipedia.org)"
            )
            self.assertListEqual(
                [
                    ("link", "https://boot.dev"),
                    ("another link", "https://wikipedia.org"),
                ],
                matches,
            )

        def test_extract_link_only(self):
           text = "This is text with a [link](https://boot.dev) and [another link](https://wikipedia.org)"
           result = extract_markdown_links(text)
           self.assertListEqual(
               [
                   ("link", "https://boot.dev"),
                   ("another link", "https://wikipedia.org"),
               ],
                result,
            )
        # def test_extract_markdown_images(self):
        #     matches = extract_markdown_images(
        #         "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        #     )
        #     self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

        def test_extract_image_but_with_links(self):
            text = "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) and [obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
            result = extract_markdown_images(text)
            self.assertListEqual(
                [("rick roll", "https://i.imgur.com/aKaOqIh.gif"),],
                result,
                )
        # def test_extract_link_only_but_with_images(self):
        #     text = "This is text with a link ![to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)"
        #     result = extract_markdown_images(text)
        #     self.assertListEqual(
        #         [("to youtube", "https://www.youtube.com/@bootdotdev"),],
        #         result,
        #     )



if __name__ == "__main__":
    unittest.main()
