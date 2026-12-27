from textnode import TextNode, TextType
from extract import extract_markdown_images, extract_markdown_links

def find_delimiters(text: str, delimiter: str) -> list[int]:
    result = []
    if len(delimiter)==0:
        return result
    for i in range(0, len(text)-(len(delimiter)-1)):
        matched = True
        for j in range(0, len(delimiter)):
            if text[i+j] != delimiter[j]:
                matched = False
                break
        if matched:
            result.append(i)
    return result

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    result = []
    for n in old_nodes:
        if n.text_type == TextType.TEXT:
            idxs = find_delimiters(n.text, delimiter)
            last_idx = 0
            if 0 != (len(idxs)%2):
                raise Exception(f"Missing closing delimiter {delimiter}")
            while len(idxs) >= 2:
                initial = n.text[0:idxs[0]]
                if len(initial) > 0:
                    result.append(TextNode(initial, TextType.TEXT))
                m = TextNode(n.text[idxs[0]+len(delimiter):idxs[1]], text_type)
                result.append(m)
                last_idx = idxs[1]+len(delimiter)
                idxs = idxs[2:]
            final = n.text[last_idx:]
            if len(final)>0:
                result.append(TextNode(final, TextType.TEXT))
        else:
            result.append(n)
    return result

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for n in old_nodes:
        if n.text_type == TextType.TEXT:
            remaining_text = n.text
            img_metadata = extract_markdown_images(n.text)
            while len(img_metadata) > 0:
                image_alt = img_metadata[0][0]
                image_link = img_metadata[0][1]
                sections = remaining_text.split(f"![{image_alt}]({image_link})", 1)
                if len(sections[0]) > 0:
                    result.append(TextNode(sections[0], TextType.TEXT))
                result.append(TextNode(image_alt, TextType.IMAGE, image_link))

                remaining_text = sections[1]
                img_metadata = img_metadata[1:]

            if len(remaining_text)>0:
                result.append(TextNode(remaining_text, TextType.TEXT))
        else:
            result.append(n)
    return result

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    result = []
    for n in old_nodes:
        if n.text_type == TextType.TEXT:
            remaining_text = n.text
            link_metadata = extract_markdown_links(n.text)
            while len(link_metadata) > 0:
                link_text = link_metadata[0][0]
                link_dest = link_metadata[0][1]
                sections = remaining_text.split(f"[{link_text}]({link_dest})", 1)

                if len(sections[0])>0:
                    result.append(TextNode(sections[0], TextType.TEXT))
                result.append(TextNode(link_text, TextType.LINK, link_dest))
                remaining_text = sections[1]
                link_metadata = link_metadata[1:]

            if len(remaining_text)>0:
                result.append(TextNode(remaining_text, TextType.TEXT))
        else:
            result.append(n)
    return result

def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = []
    nodes.append(TextNode(text, TextType.TEXT))
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
