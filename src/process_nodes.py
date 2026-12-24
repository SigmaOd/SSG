
import re



from textnode import TextNode, TextType


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        block = block.strip()
        filtered_blocks.append(block)
    return filtered_blocks

def extract_markdown_images(text:str) -> list[tuple]:
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches


def extract_markdown_links(text:str) -> list[tuple]:
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    matches = re.findall(pattern, text)
    return matches

markdown_format_map: dict = {
    "**": TextType.BOLD,
    "_": TextType.ITALIC,
    "`": TextType.CODE
}

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str="") -> list[TextNode]:
    delimiter_type = TextType.TEXT

    if delimiter != "":
        if delimiter not in markdown_format_map:
            raise TypeError("Error, can only split on bold, italic or code markers for now")
        delimiter_type = markdown_format_map[delimiter]
    if len(old_nodes) == 0:
        return []

    new_nodes: list[TextNode] = []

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

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        images = extract_markdown_images(original_text)
        if len(images) == 0:
            new_nodes.append(old_node)
            continue
        for image in images:
            sections = original_text.split(f"![{image[0]}]({image[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, image section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(
                TextNode(
                    image[0],
                    TextType.IMAGE,
                    image[1],
                )
            )
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue
        original_text = old_node.text
        links = extract_markdown_links(original_text)
        if len(links) == 0:
            new_nodes.append(old_node)
            continue
        for link in links:
            sections = original_text.split(f"[{link[0]}]({link[1]})", 1)
            if len(sections) != 2:
                raise ValueError("invalid markdown, link section not closed")
            if sections[0] != "":
                new_nodes.append(TextNode(sections[0], TextType.TEXT))
            new_nodes.append(TextNode(link[0], TextType.LINK, link[1]))
            original_text = sections[1]
        if original_text != "":
            new_nodes.append(TextNode(original_text, TextType.TEXT))
    return new_nodes

# def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:

#     new_nodes = []
#     for old_node in old_nodes:
#         if isinstance(old_node, TextNode):
#             if old_node.text_type != TextType.TEXT:
#                         new_nodes.append(old_node)
#                         continue
#             # split_nodes = []
#             text = old_node.text
#             matches = extract_markdown_images(text)
#             if len(matches) == 0:
#                 new_nodes.append(old_node)
#                 continue
#             for match in matches:
#                 image_text = match[0]
#                 url = match[1]
#                 delimiter = f"![{link_text}]({url})"
#                 split_text = text.split(delimiter, maxsplit=1)
#                 length = len(split_text)
#                 if split_text[0] == "":
#                     continue
#                 if length != 2:
#                     raise ValueError("Error: Invalid Markdown syntax. check your formatting.")
#                 if len(split_text[0]) != "":
#                     new_node = TextNode(split_text[0], TextType.TEXT)
#                     new_nodes.append(new_node)
#                 new_image_node = TextNode(image_text, TextType.LINK, url)
#                 new_nodes.append(new_image_node)
#                 text = split_text[1]
#                 if text != "":
#                     new_nodes.append(TextNode(text, TextType.TEXT))
#             # new_nodes.extend(split_nodes)
#         else:
#             raise TypeError("Error: can only split TextNodes")
#     return new_nodes


# def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:

#     new_nodes = []
#     for old_node in old_nodes:
#         if isinstance(old_node, TextNode):
#             if old_node.text_type != TextType.TEXT:
#                         new_nodes.append(old_node)
#                         continue
#             # split_nodes = []
#             text = old_node.text
#             matches = extract_markdown_links(text)
#             if len(matches) == 0:
#                 new_nodes.append(old_node)
#                 continue
#             for match in matches:
#                 link_text = match[0]
#                 url = match[1]
#                 delimiter = f"[{link_text}]({url})"
#                 split_text = text.split(delimiter, maxsplit=1)
#                 length = len(split_text)
#                 if split_text[0] == "":
#                     continue
#                 if length != 2:
#                     raise ValueError("Error: Invalid Markdown syntax. check your formatting.")
#                 if len(split_text[0]) != "":
#                     new_node = TextNode(split_text[0], TextType.TEXT)
#                     new_nodes.append(new_node)
#                 new_link_node = TextNode(link_text, TextType.LINK, url)
#                 new_nodes.append(new_link_node)
#                 text = split_text[1]
#                 if text != "":
#                     new_nodes.append(TextNode(text, TextType.TEXT))
#             # new_nodes.extend(split_nodes)
#         else:
#             raise TypeError("Error: can only split TextNodes")
#     return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**")
    nodes = split_nodes_delimiter(nodes, "_")
    nodes = split_nodes_delimiter(nodes, "`")
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
