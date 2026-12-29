# A · Full de referència

## Capturar

```bash
sudo tcpdump -i eth0 -w f.pcap 'host 10.0.0.1 and port 443'
sudo tcpdump -i eth0 -w f.pcap -C 100 -W 10          # 10 fitxers de 100 MB
sudo tcpdump -i eth0 -s 128 -w f.pcap                # només el principi de cada paquet
```

## Resumir

| Vull… | Ordre |
| --- | --- |
| Paquets i durada | `capinfos -c -u f.pcap` |
| Protocols | `tshark -r f.pcap -q -z io,phs` |
| Equips | `tshark -r f.pcap -q -z endpoints,ip` |
| Converses | `tshark -r f.pcap -q -z conv,tcp` |
| Seguir una conversa | `tshark -r f.pcap -q -z follow,tcp,ascii,0` |
| Treure columnes | `tshark -r f.pcap -Y FILTRE -T fields -e CAMP` |

## Diagnosi ràpida

| Veig | Penso |
| --- | --- |
| ARP sense resposta | No hi és, o una altra VLAN |
| DNS sense resposta | Servidor DNS o camí |
| `NXDOMAIN` | El nom no existeix |
| SYN → RST | Servei aturat |
| SYN, SYN, SYN | Tallafocs o equip apagat |
| Salutació ràpida, resposta lenta | Aplicació |
| Moltes retransmissions | Pèrdues |
| `Zero Window` | El receptor no dona l'abast |
| ICMP *Fragmentation needed* | MTU, sovint amb VPN |

## Senyals

| Senyal | Filtre de partida |
| --- | --- |
| Escaneig | `tcp.flags.syn==1 && tcp.flags.ack==0`, comptant ports |
| Balisa | `tls.handshake.type==1` cap a fora, mirant intervals |
| Túnel DNS | `dns.qry.name.len > 50` |
| ARP duplicat | `arp.duplicate-address-detected` |
| DHCP fals | `dhcp.option.dhcp == 2`, comptant servidors |
| Contrasenyes en clar | `ftp.request.command == "PASS" \|\| http.authbasic` |

## Errors

| Diu | Mira |
| --- | --- |
| `You don't have permission to read the file` | AppArmor, a Ubuntu 26.04: la regla és a la [portada](../index.md) |
| `You don't have permission to capture` | Captura amb `sudo tcpdump` i analitza com a usuari |
| `isn't a valid display filter` | Has fet servir la sintaxi de captura |
