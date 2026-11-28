# Gelson - achados antes do merge

1. Identificação da Organização e Presença Física
A organização selecionada para a realização deste trabalho foi a Câmara Municipal de Sines, entidade pertencente à Administração Pública Local, responsável pela gestão e administração do município de Sines. As suas competências abrangem diversas áreas de interesse público, nomeadamente educação, urbanismo, ambiente, ação social, habitação, cultura, transportes e proteção civil.
A sede da organização encontra-se nos Paços do Concelho, localizados no Largo Ramos da Costa, 21-A, 7520-159 Sines. A entidade disponibiliza como contacto institucional o número telefónico +351 269 630 600 e o endereço de correio eletrónico geral@mun-sines.pt. O website institucional encontra-se disponível em https://www.sines.pt.
Durante a recolha passiva foram igualmente identificadas referências públicas a outras instalações e serviços municipais, nomeadamente estruturas de atendimento em Porto Covo, instalações técnicas na zona de São Marcos e serviços operacionais associados à Zona Industrial Ligeira 2 (ZIL 2).
Relativamente à segurança física, a avaliação foi limitada à informação disponibilizada publicamente, não tendo sido realizadas deslocações, testes de controlo de acesso ou qualquer tentativa de interação com os sistemas físicos da organização. A informação visual publicamente disponível deverá ser considerada apenas como contexto, não permitindo confirmar a eficácia dos mecanismos de segurança implementados.
2. Pegada lógica e de infraestrutura 
Com base nos resultados recolhidos através de nslookup e consultas RDAP, foi possível identificar informação pública sobre o domínio principal e dois dos seus subdomínios.
2.1 Domínios identificados
Domínio
                           Finalidade
sines.pt
                   Website institucional
servicosonline.sines.pt
                    Portal de serviços online
sig.sines.pt
                    Sistema de Informação Geográfica (SinesGeo)

2.2 Endereços IP e DNS reverso
A consulta do histórico DNS do domínio sines.pt permitiu identificar quatro endereços IPv4 anteriormente associados ao domínio, evidenciando alterações no seu endereçamento ao longo do tempo.
O registo mais antigo identificado corresponde ao endereço 193.227.239.57, associado à Claranet Limited, com última observação em 7 de dezembro de 2017.
Posteriormente, foi identificado o endereço 62.28.222.60, associado à entidade Serviços de Comunicações e Multimédia, S.A., cuja última observação ocorreu em 9 de dezembro de 2021.
Em julho de 2025, o domínio encontrava-se associado ao endereço 193.126.238.122, pertencente à NOS Comunicações. Mais recentemente, foi identificado o endereço 195.23.140.168, igualmente associado à NOS Comunicações, com última observação em 21 de outubro de 2026.
Domínio
Endereço IP
ASN
DNS reverso
sines.pt
195.23.140.168
AS2860
195-23-140-168.net.novis.pt
servicosonline.sines.pt
213.228.152.6
AS13156
est-213-228-152-6.netvisao.pt
sig.sines.pt
213.228.152.4
AS13156
est-213-228-152-4.netvisao.pt

2.3 Informação dos operadores de rede
Bloco IP
Entidade indicada no RDAP
País
195.23.140.0/24
NOS Comunicações, S.A.
Portugal
213.228.152.0/24
NOWO
Portugal
Os nomes DNS reversos são compatíveis com infraestruturas associadas à Novis e à Netvisão.



2.4 Servidores DNS
O domínio sines.pt utiliza quatro nameservers da ClouDNS:
Nameserver
IPv4
dns3.cloudns.net
185.136.96.88
dns4.cloudns.net
185.136.97.88
dns7.cloudns.net
185.136.98.88
dns8.cloudns.net
185.136.99.88

2.5 Relação entre os subdomínios
As consultas diretamente ao servidor dns3.cloudns.net confirmaram:
	•	servicosonline.sines.pt → 213.228.152.6
	•	sig.sines.pt → 213.228.152.4
Ambos os subdomínios são resolvidos pela zona principal sines.pt. 
2.6 Identificação dos serviços externos de correio eletrónico
No âmbito da análise da infraestrutura externa, foi realizada uma consulta aos registos DNS do domínio mun-sines.pt, utilizado no endereço institucional geral@mun-sines.pt.
A consulta permitiu identificar um registo MX com preferência 10, direcionado para o servidor munsines-pt0i.mail.protection.outlook.com.
O servidor encontra-se associado à infraestrutura Microsoft, tendo sido identificados os endereços IPv4 52.101.209.31 e IPv6 2a01:111:f403:ca04::e. A informação disponibilizada associa o endereço IPv4 ao sistema autónomo AS8075, pertencente à Microsoft Corporation.
O nome do servidor identificado é característico do Microsoft Exchange Online Protection, serviço da Microsoft destinado à proteção e filtragem de mensagens de correio eletrónico.
3. Análise de metadados
A análise de seis ficheiros PDF através do ExifTool 13.64 permitiu identificar diferenças nos processos de criação e tratamento documental. Dois documentos — as atas n.º 22 e n.º 23 — apresentam como ferramenta de criação e produção uma impressora multifunções Xerox AltaLink C8135. Os restantes quatro documentos indicam o Microsoft Word 2019 ou Microsoft Word para Microsoft 365 como ferramenta de criação, tendo sido posteriormente processados com a biblioteca iTextSharp 5.5.13.1.
Foram também identificados campos de autoria nos metadados de quatro documentos: Vera Sousa, Liliana Duarte, Dina Justo e Cristina Torpes. As duas atas não apresentam o campo Autor preenchido.
A análise das datas de criação e modificação revelou que os ficheiros foram sujeitos a diferentes momentos de produção e tratamento. Foram ainda identificados identificadores únicos de documento (DocumentID e InstanceID), que permitem distinguir as versões ou instâncias dos ficheiros, embora não revelem, por si só, o histórico completo das alterações.
Um dos resultados mais relevantes surgiu da análise do fluxo alternativo do Windows Zone.Identifier, presente nos seis ficheiros. Todos apresentam ZoneId=3, classificação associada à zona da Internet, e contêm os campos HostUrl e ReferrerUrl com endereços alojados no domínio oficial www.sines.pt. 
4. Estrutura organizacional e distribuição de pelouros da Câmara Municipal de Sines (Inteligência sobre Colaboradores)
O Despacho n.º 45435/2025, de 10 de novembro, formalizou a redistribuição dos pelouros da Câmara Municipal de Sines, identificando três responsáveis políticos e as respetivas áreas de competência. 


A distribuição ficou organizada da seguinte forma:
	•	Álvaro dos Santos Beijinha (Presidente): responsável pela coordenação geral, administração e finanças, planeamento, recursos tecnológicos, comunicação, desenvolvimento económico, turismo, desporto e assuntos jurídicos, entre outras áreas.
	•	Fernanda Maria da Silva Duarte (Vereadora): responsável pela gestão urbanística, obras municipais, proteção civil, serviços urbanos, águas e saneamento, ambiente, educação, mobilidade e fiscalização.
	•	Ana Isabel Dias Correia (Vereadora): responsável pelas áreas da habitação, cultura, juventude, associativismo, saúde, ação social e recursos humanos e formação.
A análise do despacho permite compreender a distribuição das responsabilidades políticas e identificar os interlocutores do executivo municipal nas principais áreas de atividade. Destacam-se os domínios da administração, tecnologia, infraestruturas, serviços públicos, desenvolvimento económico e ação social.
5. Informação de negócio 
A análise OSINT à Câmara Municipal de Sines permitiu recolher informação relevante sobre a sua estrutura organizacional, recursos humanos, gestão financeira, contratação pública, projetos de investimento, relações institucionais e infraestrutura tecnológica.
Ao nível dos recursos humanos, o Mapa de Pessoal de 2026 identifica 636 postos de trabalho previstos, dos quais 564 se encontravam preenchidos e 72 por preencher, correspondendo a uma taxa de ocupação de aproximadamente 88,7%. Destaca-se ainda a existência de sete postos previstos na área de sistemas e tecnologias de informação, dos quais cinco estavam preenchidos.
Relativamente à gestão financeira, foi identificado um orçamento municipal de 41,5 milhões de euros para 2026, com despesas significativas em pessoal, aquisição de bens e serviços e investimento em infraestruturas.
Na área da contratação pública, foram identificados 191 contratos entre janeiro e agosto de 2026, num valor aproximado de 8,9 milhões de euros. Entre os principais fornecedores encontram-se empresas ligadas à energia, construção civil, urbanização e serviços ambientais, evidenciando a importância das relações comerciais externas para o funcionamento municipal.
Ao nível dos projetos e investimentos, foram identificadas iniciativas financiadas pelo Portugal 2020 e pelo Plano de Recuperação e Resiliência (PRR), nomeadamente nas áreas da habitação, educação, desenvolvimento económico, cultura e requalificação urbana.
Na componente tecnológica, foram identificadas relações contratuais com empresas como a Aquasis, Visualforma, SECTOR ZERO e Wire Maze, responsáveis por serviços relacionados com sistemas de informação, comunicações, suporte informático e manutenção dos websites institucionais. Os quatro contratos identificados representam um valor conjunto de 55.832,41 euros.
Foram igualmente identificadas relações institucionais através de participações municipais em associações e outras entidades, demonstrando a existência de uma rede de cooperação económica e institucional.
