# Evidências — recon TPDE Grupo 12

Capturas feitas a 11 de dezembro de 2026, com o perfil real do Chromium
(cópia em `~/chrome-evidence-profile`) e janela ativa via Spectacle; comandos
de terminal em janela Konsole. Tudo é recolha passiva: Shodan, crt.sh, RDAP,
Wayback e GitHub, sem contacto com infraestrutura da Câmara.

| # | Ficheiro | O que mostra | Lead / passo |
|---|---|---|---|
| 01 | `01_shodan_host_213.228.191.205.png` | Página do host 213.228.191.205: NOWO/AS13156, Connectra Check Point, 443, 403, último registo | Lead VPN (`mun-sines.pt`), I10 |
| 02 | `02_shodan_search_hostname_sines.pt.png` | Busca `hostname:sines.pt` com resultados e ports | I7/I8 |
| 03 | `03_shodan_search_wildcard_cert_cn.png` | Busca por CN `*.sines.pt` | I7/I10 |
| 04 | `04_shodan_search_ssl_wildcard.png` | Busca `ssl:"*.sines.pt"` | I7 |
| 05 | `05_shodan_search_ssl_mun_sines.png` | Busca `ssl:"mun-sines.pt"` (registo único) | I10 |
| 06 | `06_shodan_search_fwcms_cert.png` | Busca do CN `FW-CMS VPN Certificate` | I10 |
| 07 | `07_shodan_search_port8443.png` | Busca `hostname:sines.pt port:8443` | I10 |
| 08 | `08_shodan_host_195.23.140.168.png` | Host partilhado (cm-pontedelima.pt), 80/443 | I5/I7, caveat de vhost |
| 09 | `09_internetdb_195.23.140.168.png` | InternetDB: ports 80/443, CPEs, hostnames | I7 |
| 10 | `10_internetdb_213.228.152.6.png` | InternetDB 213.228.152.6 | I9 |
| 11 | `11_internetdb_213.228.152.4.png` | InternetDB 213.228.152.4 (tags/CVEs, não confirmadas) | I9, leads CVE |
| 12 | `12_internetdb_193.126.238.122.png` | InternetDB 193.126.238.122 | I7 |
| 13 | `13_internetdb_62.28.222.60.png` | InternetDB 62.28.222.60 ("No information") | I7 |
| 14 | `14_internetdb_193.227.239.57.png` | InternetDB 193.227.239.57 (tags históricas) | I7 |
| 20 | `20_terminal_dns.png` | `dig`: A/NS/MX/TXT de `sines.pt` e A dos subdomínios | I2/I3/I10 |
| 21 | `21_terminal_dns_auth.png` | `dig @dns3.cloudns.net` para servicosonline/sig e NS | I11 |
| 22 | `22_terminal_mx_ptr.png` | MX de `mun-sines.pt`, A do host MX e PTR de 195.23.140.168 | I12/I8 |
| 23 | `23_terminal_rdap.png` | RDAP RIPE de 213.228.191.205 e 213.228.152.4 (NOWO/AS13156) | I10/I9 |
| 24 | `24_terminal_internetdb.png` | InternetDB por curl para as seis IPs | I5/I7 |
| 25 | `25_terminal_rdap_ip.png` | RDAP RIPE de 195.23.140.168 (NOS) | I8 |
| 30 | `30_crt_sh_sines.png` | crt.sh: certificados `*.sines.pt` / `sines.pt` | I9/CT |
| 31 | `31_github_search_sines.png` | GitHub: 0 repositórios, 325 resultados de code (login) | L1 |
| 32 | `32_wayback_cdx_sines.png` | CDX API: primeiras capturas de `sines.pt` | F4 |
| 33 | `33_rdap_web_213.228.191.205.png` | RDAP web (RIPE) do IP 213.228.191.205 | I10 |
| 34 | `34_sines_pt_home.png` | Página oficial do Município de Sines | O1/O2 |

Notas:

- O perfil do Chromium foi copiado para `~/chrome-evidence-profile`; não havia
  sessão ativa de Shodan nesse perfil, por isso as capturas 01-08 são a visão
  pública (não autenticada) dos mesmos endpoints.
- A busca de code do GitHub exige login; a captura 31 mostra a pesquisa de
  repositórios (0 resultados) e o contador de code (325).
- O RDAP de domínio `.pt` não está no bootstrap do rdap.org (404); por isso a
  evidência de registo usa RDAP de IPs (RIPE) e os ficheiros `whois_*.txt`.
- `24_terminal_internetdb.png` mostra a saída completa das seis consultas; a
  janela só revela a parte visível no momento da captura.

## Street View (pendente)

As capturas de Google Street View foram removidas porque as janelas não fechavam
no sitio certo. Ficam apenas os pontos, para repetir com o formato correto:

| Local | Coordenadas (Nominatim) |
|---|---|
| Paços do Concelho / Largo Ramos da Costa | 37.9545901, -8.8644094 |
| Porto Covo | 37.8517287, -8.7918410 |
| São Marcos (Travessa de São Marcos) | 37.9551605, -8.8604377 |
| Zona Industrial Ligeira 2 | 37.9582269, -8.8475583 |

Formato de link a usar (exemplo fornecido, Paços do Concelho):

@url:`https://www.google.com/maps/@37.9546424,-8.8645036,39a,75y,353.17h,91.3t/data=!3m7!1e1!3m5!1s5h6sqsaTQx5YZk4_nXaJtw!2e0!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D-1.3039459915326717%26panoid%3D5h6sqsaTQx5YZk4_nXaJtw%26yaw%3D353.16521444683366!7i16384!8i8192?entry=ttu`