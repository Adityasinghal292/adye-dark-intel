"""IOC type detection heuristics."""
import re

IPV4 = re.compile(r"^\d{1,3}(\.\d{1,3}){3}$")
DOMAIN = re.compile(r"^(?=.{1,253}$)([a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,}$", re.I)
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
HASH_MD5 = re.compile(r"^[a-f0-9]{32}$", re.I)
HASH_SHA1 = re.compile(r"^[a-f0-9]{40}$", re.I)
HASH_SHA256 = re.compile(r"^[a-f0-9]{64}$", re.I)
CVE = re.compile(r"^CVE-\d{4}-\d{4,7}$", re.I)
URL = re.compile(r"^https?://", re.I)


def detect_ioc_type(value: str) -> str:
    v = value.strip()
    if CVE.match(v):
        return "cve"
    if IPV4.match(v):
        return "ip"
    if EMAIL.match(v):
        return "email"
    if URL.match(v):
        return "url"
    if HASH_MD5.match(v) or HASH_SHA1.match(v) or HASH_SHA256.match(v):
        return "hash"
    if DOMAIN.match(v):
        return "domain"
    return "all"
