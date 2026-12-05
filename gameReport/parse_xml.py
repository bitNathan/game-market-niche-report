import xml.etree.ElementTree as ET


# TODO parse into standardized format for checking diffs across sources and
# storing to .db for later queries efficiently
def parse_xml_to_dict(xml: str) -> dict:
    """Convert an XML document into nested dicts keyed by tag name.

    Text is kept as is. Repeated tags become a list, and "item" is always
    a list so feeds with a single entry have the same shape as the rest.
    Tag attributes are not included.
    """
    root = ET.fromstring(xml)
    return {root.tag: _element_to_value(root)}


def _element_to_value(element: ET.Element):
    if len(element) == 0:
        return element.text or ""

    result = {}
    for child in element:
        result.setdefault(child.tag, []).append(_element_to_value(child))

    return {
        tag: values if tag == "item" or len(values) > 1 else values[0]
        for tag, values in result.items()
    }
