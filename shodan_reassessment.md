# Passive Shodan Reassessment — Sines

**Collected:** 2026-12-06, via Shodan's indexed search/host pages only. No requests were sent to Sines infrastructure. This is a third-party index snapshot, not an active test or an independent confirmation of current configuration.

## Search queries

- [`hostname:sines.pt`](https://www.shodan.io/search?query=hostname%3Asines.pt) — 5 records
- [`ssl.cert.subject.cn:"*.sines.pt"`](https://www.shodan.io/search?query=ssl.cert.subject.cn%3A%22%2A.sines.pt%22) — 5 records
- [`ssl:"*.sines.pt"`](https://www.shodan.io/search?query=ssl%3A%22*.sines.pt%22) — 6 records
- [`ssl:"mun-sines.pt"`](https://www.shodan.io/search?query=ssl%3A%22mun-sines.pt%22) and [`ssl.cert.subject.cn:"FW-CMS VPN Certificate"`](https://www.shodan.io/search?query=ssl.cert.subject.cn%3A%22FW-CMS%20VPN%20Certificate%22) — each returned the same single record (`213.228.191.205`)
- [`hostname:sines.pt port:8443`](https://www.shodan.io/search?query=hostname%3Asines.pt%20port%3A8443) — 1 record
- Exact hostname searches for `servicosonline.sines.pt`, `sig.sines.pt`, `mun-sines.pt`, and `informa.sines.pt` returned no results.

## Observations

### Potential VPN endpoint associated with `mun-sines.pt` — investigate as a lead

Shodan indexed `213.228.191.205:443` on 2026-12-06 10:11:33 UTC. The record identifies the network as NOWO / AS13156 and labels the service `Connectra Check Point Web Security httpd`; its recorded response was HTTP 403 with `Server: CPWS`.

The recorded TLS certificate names `FW-CMS VPN Certificate`, with issuer organization `CHKPT-MGMT.mun-sines.pt.wmxjap`; its SAN contains a private RFC1918 IPv4 address (redacted here). The certificate validity in the record is 2026-07-28 through 2027-07-29. This is a strong public association with the municipal mail domain and a useful lead for the assigned passive-recon deliverable. It does **not** establish that the endpoint is an exploitable weakness, that the certificate is misconfigured, or that the VPN permits access.

Source: [Shodan host record](https://www.shodan.io/host/213.228.191.205), [wildcard certificate search](https://www.shodan.io/search?query=ssl%3A%22*.sines.pt%22).

### `sines.pt` wildcard certificate and multiple IPs

The wildcard-certificate search showed records for `213.228.152.4`, `.5`, `.6`, and `.7`, with observations dated 2026-11-25 to 2026-12-05. All were attributed by Shodan to NOWO / AS13156 and associated with `sines.pt` and `*.sines.pt` certificates. Recorded banners varied: Jetty 9.4.52 and Apache 2.4.46/OpenSSL 1.1.1i on `.4`; Microsoft IIS 10.0 on `.7`; Microsoft-HTTPAPI on `.5` and `.6`. The `hostname:sines.pt` search exposed these same five service observations across `.4`–`.7`.

Treat software/version banners and their CVE implications as **unverified leads**: an IP-level scan or default virtual host does not prove which service serves the municipal hostname, whether the version is current, or whether the service is vulnerable. The coexistence of multiple IPs and different banners makes vhost/provider attribution particularly important. No direct vhost checks were made because the assignment prohibits direct target interaction.

### Main web IP appears shared; do not attribute its stack to Sines

Shodan's host page for `195.23.140.168` (last seen 2026-12-06) showed municipal hostnames/domains unrelated to Sines (including Palmela and Penafiel/Penafiel-related names), NOS / AS1897, ports 80 and 443, and a Ruby/Rails/nginx fingerprint. The port-80 record redirected to another municipality. Shodan InternetDB also lists unrelated hostnames there. This is evidence that the IP is shared or otherwise has unrelated virtual hosts; the Ruby/Rails/nginx fingerprint must **not** be reported as Sines technology without hostname-specific passive evidence.

Source: [Shodan host record](https://www.shodan.io/host/195.23.140.168).

## InternetDB cross-check

Shodan InternetDB lookups of addresses already listed in the group repository produced:

| IP | InternetDB snapshot | Interpretation |
|---|---|---|
| `195.23.140.168` | Ports 80/443; Ruby, jQuery, Rails, nginx CPEs; no listed CVEs; unrelated municipal hostnames | Shared-host attribution caveat above; not a Sines vulnerability finding |
| `213.228.152.6` | Port 443; Windows CPE; no listed CVEs; `sines.pt` and provider PTR names | Provider-level lead only |
| `213.228.152.4` | Ports 443/8443; numerous CPE/CVE tags | Unvalidated inventory tags; no vulnerability confirmed, and vhost/ownership attribution unresolved |
| `193.126.238.122` | Ports 80/443; no CPEs or CVEs; provider PTR | Historical association from existing notes, not proof of present Sines service |
| `62.28.222.60` | No InternetDB record | No conclusion |
| `193.227.239.57` | Apache/CentOS/OpenSSL CPEs and many CVE tags; hostnames point to `diarias.com` and related names | Historical Sines attribution is unverified; do not attribute current tags to Sines |

InternetDB is an IP-level, third-party aggregation. Its CPE/CVE labels are not confirmation that a vulnerable product is installed on a Sines-controlled host. The detailed Shodan host API returned HTTP 401 without an API credential; browser-rendered Shodan search/host pages were used instead.

## Reporting guidance

1. Add the Check Point VPN/certificate association to the report as a **passive lead**, supported by the Shodan record and collection timestamp. Recommend that the organization verify ownership and intended exposure through its own asset owner; do not test it.
2. Do not claim a CVE, vulnerable service, exploitable VPN, or misconfiguration from these records alone.
3. Reconcile the apparent mismatch between the report's `195.23.140.168` assignment and Shodan's unrelated municipal vhosts before attributing any stack or headers to Sines.
4. Keep these records separate from direct observations: the assignment expressly prohibits direct interaction and active scanning.
