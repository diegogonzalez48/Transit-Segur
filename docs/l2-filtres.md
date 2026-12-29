# L2 · Trobar l'agulla

!!! abstract "En 1 minut"
    No es llegeix paquet a paquet. Primer un **resum**, després un **filtre** i al final un paquet.

## Dos filtres diferents

| | Captura | Visualització |
| --- | --- | --- |
| Quan | Mentre es captura | Després |
| Escriptura | `host 10.0.0.1 and port 53` | `ip.addr == 10.0.0.1 && dns` |
| Si t'equivoques | **Has perdut les dades** | Torna-hi |

## De gran a petit

```bash
F=exemples/captures/cas6.pcap
capinfos -c -u $F                         # quants paquets, quanta estona
tshark -r $F -q -z io,phs                 # quins protocols
tshark -r $F -q -z endpoints,ip           # qui hi és
tshark -r $F -q -z conv,tcp               # qui parla amb qui
```

Amb això ja saps on mirar, i encara no has vist cap paquet.

## Els filtres que faràs servir

| Vull veure… | Filtre |
| --- | --- |
| Un equip | `ip.addr == 10.10.20.45` |
| D'aquest cap a aquell | `ip.src == A && ip.dst == B` |
| Intents de connexió | `tcp.flags.syn == 1 && tcp.flags.ack == 0` |
| Connexions rebutjades | `tcp.flags.reset == 1` |
| Repeticions | `tcp.analysis.retransmission` |
| Preguntes de DNS | `dns.flags.response == 0` |
| DNS que falla | `dns.flags.rcode != 0` |
| Noms de webs xifrats | `tls.handshake.extensions_server_name` |
| Un text | `frame contains "PASS"` |

!!! danger "🔒 La trampa del «diferent de»"
    Per treure un equip, escriu `!(ip.addr == 10.0.0.1)`. La forma `ip.addr != 10.0.0.1` ha volgut dir coses diferents segons la versió: amb les velles deixava passar gairebé tot, perquè **un** dels dos extrems sempre és un altre.

## Treure columnes

```bash
tshark -r F -Y 'dns.flags.response == 0' -T fields -e ip.src -e dns.qry.name | sort | uniq -c | sort -rn | head
```

És el patró que més et servirà: **filtre → camps → comptar**. Per saber com es diu un camp, fes-hi clic a Wireshark i mira a baix a l'esquerra.

## Desar només un tros

```bash
tshark -r gran.pcap -Y 'ip.addr == 10.10.20.45' -w petit.pcap
```

## Prova-ho

A `cas6.pcap`, amb una sola ordre cadascuna: quants equips hi ha? Quantes connexions TCP? Quines adreces web s'han demanat?

??? success "Resposta"
    ```bash
    tshark -r exemples/captures/cas6.pcap -q -z endpoints,ip
    tshark -r exemples/captures/cas6.pcap -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' | wc -l
    tshark -r exemples/captures/cas6.pcap -Y http.request -T fields -e http.host -e http.request.uri
    ```
    Tres equips, tres connexions i `/factures?mes=1`, `2` i `3`.
