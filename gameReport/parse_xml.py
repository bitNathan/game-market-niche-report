import xml.etree.ElementTree as ET
from typing import Optional, TypedDict


# TODO parse into standardized GameRecord format for appending to JSONL
# and storing to .db for later queries efficiently


class GameRecord(TypedDict):
    timestamp: Optional[str]
    id: Optional[int]  # must hash reproducable across runs
    slug: Optional[str]  # "<dev>/<name>" from url
    rank: Optional[int]  # derived from url
    url: Optional[str]
    developer: Optional[str]
    name: Optional[str]
    description: Optional[str]
    genre: Optional[str]
    tags: list[str]
    full_price_cents: Optional[int]
    discount_percent: int
    is_free: Optional[bool]
    platforms: list[str]
    publish_date: Optional[str]
    last_updated_date: Optional[str]


def new_game_record() -> GameRecord:
    return {
        "timestamp": None,
        "id": None,
        "slug": None,
        "rank": None,
        "url": None,
        "developer": None,
        "name": None,
        "description": None,
        "genre": None,
        "tags": [],
        "full_price_cents": None,
        "discount_percent": 0,
        "is_free": None,
        "platforms": [],
        "publish_date": None,
        "last_updated_date": None,
    }


# TODO update function below for rerpoducability using type hint above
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
