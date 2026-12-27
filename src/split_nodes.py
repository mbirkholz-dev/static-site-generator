from textnode import TextNode, TextType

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

