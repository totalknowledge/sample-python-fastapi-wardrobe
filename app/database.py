import os
from typing import Optional
from wardrobe_client import WardrobeClient

# Local embedded path by default; set to wardrobe://host:24842 or wardrobe+unix:///path.sock for remote access
WARDROBE_TARGET = os.getenv("WARDROBE_TARGET") or "./data/wardrobe"
WARDROBE_PROFILE = os.getenv("WARDROBE_PROFILE")

_client: Optional[WardrobeClient] = None


def get_client() -> WardrobeClient:
    global _client
    if _client is None:
        if WARDROBE_PROFILE:
            _client = WardrobeClient.open(WARDROBE_TARGET, profile=WARDROBE_PROFILE)
        else:
            _client = WardrobeClient.open(WARDROBE_TARGET)
    return _client


def close_client() -> None:
    global _client
    if _client is not None:
        _client.close()
        _client = None
