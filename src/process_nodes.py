import re

from textnode import TextNode, TextType


def extract_markdown_images(text:str) -> list[tuple]:
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches


def extract_markdown_links(text:str) -> list[tuple]:
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:

    # 1. go over each node in old_nodes:
        # switch the entire process by text_type later, but for now just switch on every type but TEXT to simply add the node to the output list using extend()
        # in the case TEXT:
                # create a new list to hold the split parts and assign the result of "`delimiter`".split(Node text) to it
                #
                # then, for each item in the new list:
                    # create a new TextNode with that element as the text and either TEXT as the type, if the index is even or or the delimiter indicated Type if the index is odd and
                    # extend the output list with that Textnode.


    markdown_format_map: dict = {
        "**": TextType.BOLD,
        "_": TextType.ITALIC,
        "`": TextType.CODE
    }
    if delimiter not in markdown_format_map:
        raise TypeError("Error, can only split on bold, italic or code markers for now")
    if len(old_nodes) == 0:
        return []



    new_nodes: list[TextNode] = []
    delimiter_type = markdown_format_map[delimiter]
    for node in old_nodes:
        if isinstance(node, TextNode):

            if len(node.text) == 0:
                break
            match node.text_type:
                case node.text_type.BOLD | node.text_type.ITALIC | node.text_type.LINK | node.text_type.CODE | node.text_type.IMAGE:
                    new_nodes.append(node)

                case node.text_type.TEXT:

                    split_nodes = []

                    split_text: list[str] = node.text.split(delimiter)
                    length = len(split_text)

                    if length % 2 == 0:
                        raise ValueError("Error: Invalid Markdown syntax. check your formatting.")

                    for index in range(length):
                        if split_text[index] == "":
                            continue
                        if index % 2 == 1:
                            split_nodes.append(TextNode(split_text[index], delimiter_type))
                        else:
                            split_nodes.append(TextNode(split_text[index], node.text_type))
                    new_nodes.extend(split_nodes)

                case _:
                    raise TypeError("Error: That's an unknown TextType")
        else:
            raise TypeError("Error: can only split TextNodes")
    return new_nodes
