"""RFC8785 canonicalization and AAT P-256 signature wrappers."""

import base64
import hashlib
from typing import Any

import rfc8785
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec


def canonical(value: Any) -> bytes:
    return rfc8785.dumps(value)


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value)).hexdigest()


def public(key: ec.EllipticCurvePrivateKey) -> str:
    return key.public_key().public_bytes(serialization.Encoding.PEM,
        serialization.PublicFormat.SubjectPublicKeyInfo).decode("ascii")


def sign(value: dict[str, Any], key: ec.EllipticCurvePrivateKey) -> dict[str, Any]:
    body = {k: v for k, v in value.items() if k != "signature"}
    signature = key.sign(canonical(body), ec.ECDSA(hashes.SHA256()))
    return {**body, "signature": base64.urlsafe_b64encode(signature).decode("ascii").rstrip("=")}


def valid_signature(value: dict[str, Any], pem: str) -> bool:
    try:
        encoded = value["signature"]
        if type(encoded) is not str:
            return False
        signature = base64.urlsafe_b64decode(encoded + "=" * (-len(encoded) % 4))
        key = serialization.load_pem_public_key(pem.encode("ascii"))
        if not isinstance(key, ec.EllipticCurvePublicKey) or not isinstance(key.curve, ec.SECP256R1):
            return False
        body = {k: v for k, v in value.items() if k != "signature"}
        key.verify(signature, canonical(body), ec.ECDSA(hashes.SHA256()))
        return True
    except (ValueError, KeyError, TypeError, InvalidSignature):
        return False
