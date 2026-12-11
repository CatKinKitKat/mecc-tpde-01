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

## Street View

Capturas com os links exatos fornecidos (panorâmicas e ângulos definidos):

| # | Ficheiro | Local | Panorâmica |
|---|---|---|---|
| 35 | `35_sv_pacos_concelho.png` | Largo Ramos da Costa / Paços do Concelho | pano `mMnIyILereA79i6qbzJVaQ` |
| 36 | `36_sv_porto_covo.png` | Baía de Porto Covo / Praia | mosaico `CIHM0ogKEICAgICEw9DL7QE` |
| 37 | `37_sv_sao_marcos.png` | Travessa de São Marcos | pano `kMnheB4TGO5xzcJFi-7BYA` |
| 38 | `38_sv_zil2.png` | ZIL 2 (132R.B) | pano `npUxnkP6JPJDJY3jjGxGEw` |

Links completos:

@url:`https://www.google.com/maps/@37.9545953,-8.8644071,39a,75y,315.06h,77.46t/data=!3m7!1e1!3m5!1smMnIyILereA79i6qbzJVaQ!2e0!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D12.539061790526631%26panoid%3DmMnIyILereA79i6qbzJVaQ%26yaw%3D315.06009903983744!7i16384!8i8192?entry=ttu`

@url:`https://www.google.com/maps/@37.8516774,-8.7917725,3a,75y,116.85h,90t/data=!3m8!1e1!3m6!1sCIHM0ogKEICAgICEw9DL7QE!2e10!3e11!6shttps:%2F%2Flh3.googleusercontent.com%2Fgpms-cs-s%2FAM4Q-U9335rB10w2tOL2IknUIju_DeoGynLan97Jr7CMoJMrKEaf9yJyvAb7jJkzkKq30zkj4a84K6Oo4y8H2vJBu8aB1X6L5n5nQRHHCO2X7d01BMI4qVnUv67hV1k3IjAE3CGgckv0KA%3Dw900-h600-k-no-pi0-ya126.84647382509948-ro0-fo100!7i6912!8i3456?entry=ttu`

@url:`https://www.google.com/maps/@37.9551804,-8.8604427,49a,90y,90t/data=!3m7!1e1!3m5!1skMnheB4TGO5xzcJFi-7BYA!2e0!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DkMnheB4TGO5xzcJFi-7BYA%26yaw%3D0!7i16384!8i8192?entry=ttu`

@url:`https://www.google.com/maps/@37.9582561,-8.8476248,71a,90y,90t/data=!3m7!1e1!3m5!1snpUxnkP6JPJDJY3jjGxGEw!2e0!6shttps:%2F%2Fstreetviewpixels-pa.clients6.google.com%2Fv1%2Fthumbnail%3Fcb_client%3Dmaps_sv.tactile%26w%3D900%26h%3D600%26pitch%3D0%26panoid%3DnpUxnkP6JPJDJY3jjGxGEw%26yaw%3D0!7i16384!8i8192?entry=ttu`

Fotos de terreno (11 dezembro, entrada do edifício principal): `fotos_terreno/`,
7 ficheiros JPEG copiados de `Downloads/gelson`.