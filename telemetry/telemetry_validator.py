import argparse
import hashlib
import hmac
import json
import os
from pathlib import Path
from checksum_validation import checksum, validate_checksum


def sign_packet(packet: dict, secret: str) -> str:
    payload = json.dumps(packet, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def validate_signature(packet: dict, signature: str, secret: str) -> bool:
    return hmac.compare_digest(sign_packet(packet, secret), signature)


def load_sample() -> dict:
    return json.loads(Path(__file__).with_name("sample-data.json").read_text(encoding="utf-8"))


def self_test() -> None:
    secret = os.getenv("AXIS_TELEMETRY_SECRET", "axis-demo-secret")
    packet = load_sample()
    current_checksum = checksum(packet)
    signature = sign_packet(packet, secret)

    assert validate_checksum(packet, current_checksum), "checksum validation failed"
    assert validate_signature(packet, signature, secret), "signature validation failed"

    tampered = dict(packet)
    tampered["risk_score"] = 12
    assert not validate_checksum(tampered, current_checksum), "tampered packet was not detected"
    assert not validate_signature(tampered, signature, secret), "tampered signature was not detected"

    print("Telemetry integrity check passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
