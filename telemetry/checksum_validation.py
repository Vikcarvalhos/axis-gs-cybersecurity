import hashlib
import json
from typing import Any, Dict


def canonical_payload(packet: Dict[str, Any]) -> str:
    return json.dumps(packet, sort_keys=True, separators=(",", ":"))


def checksum(packet: Dict[str, Any]) -> str:
    return hashlib.sha256(canonical_payload(packet).encode("utf-8")).hexdigest()


def validate_checksum(packet: Dict[str, Any], expected_checksum: str) -> bool:
    return checksum(packet) == expected_checksum
