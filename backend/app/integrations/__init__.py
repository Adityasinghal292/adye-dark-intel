"""Threat intelligence integration adapters.

Each adapter implements: name, supports (list of ioc types), and async search().
Adapters return mock data when no API key is configured.
"""
from app.integrations.nvd import NVDAdapter
from app.integrations.cisa_kev import CISAKEVAdapter
from app.integrations.mitre import MitreAdapter
from app.integrations.urlhaus import URLHausAdapter
from app.integrations.abuseipdb import AbuseIPDBAdapter
from app.integrations.virustotal import VirusTotalAdapter
from app.integrations.shodan import ShodanAdapter
from app.integrations.hibp import HIBPAdapter
from app.integrations.otx import OTXAdapter
from app.integrations.malwarebazaar import MalwareBazaarAdapter
from app.integrations.openphish import OpenPhishAdapter
from app.integrations.phishtank import PhishTankAdapter
from app.integrations.spamhaus import SpamhausAdapter
from app.integrations.securitytrails import SecurityTrailsAdapter
from app.integrations.whois import WhoisAdapter
from app.integrations.dns import DNSAdapter
from app.integrations.bgpview import BGPViewAdapter

REGISTRY = [
    NVDAdapter(), CISAKEVAdapter(), MitreAdapter(), URLHausAdapter(),
    AbuseIPDBAdapter(), VirusTotalAdapter(), ShodanAdapter(), HIBPAdapter(),
    OTXAdapter(), MalwareBazaarAdapter(), OpenPhishAdapter(), PhishTankAdapter(),
    SpamhausAdapter(), SecurityTrailsAdapter(), WhoisAdapter(), DNSAdapter(), BGPViewAdapter(),
]
