# Lab 1 · Sis avaries

**75 minuts, en parelles.** Sis tiquets, sis captures fetes a l'equip de l'usuari (`10.10.20.45`). Per a cadascun: **què passa**, **quina línia ho demostra** i **a qui li toca**.

| Tiquet | L'usuari diu | Captura |
| --- | --- | --- |
| 1 | «No em va internet» | `cas1.pcap` |
| 2 | «El web em dona error de seguida» | `cas2.pcap` |
| 3 | «El web es queda pensant i al final diu temps esgotat» | `cas3.pcap` |
| 4 | «La impressora va i ve» | `cas4.pcap` |
| 5 | «Des d'aquest matí alguns equips no van, i d'altres sí» | `cas5.pcap` |
| 6 | «El programa de factures va lentíssim, és la xarxa» | `cas6.pcap` |

```bash
tshark -r exemples/captures/cas1.pcap
```

Són curtes: amb Wireshark o amb `tshark`. Fes servir l'arbre de la [L3](../l3-no-va.md).

??? tip "Pista per al 5"
    ```bash
    tshark -r exemples/captures/cas5.pcap -Y dhcp -T fields -e ip.src -e dhcp.option.dhcp -e dhcp.option.router -e dhcp.ip.your
    ```
    El segon camp: 1 és *discover*, 2 *offer*, 3 *request*. Quants han ofert?

??? success "Solució"
    | | Què passa | La prova | A qui li toca |
    | --- | --- | --- | --- |
    | 1 | El DNS (`10.10.10.10`) no contesta | Tres preguntes, cada 5 s, i cap resposta | Qui porta el DNS, o la xarxa fins a ell |
    | 2 | L'equip hi és, però al 443 no hi escolta ningú | `RST, ACK` al cap de 0,8 ms | Qui porta el servei web: aturat o en un altre port |
    | 3 | Ningú contesta el SYN | Quatre repeticions, a 1, 2, 4 i 8 s | Tallafocs, o el servidor apagat. Capturar al servidor ho aclareix |
    | 4 | Dos equips tenen la `10.10.20.30` | Dues respostes d'ARP amb MAC diferents, a cada pregunta | Qui assigna adreces. Buscar la MAC `02:00:00:aa:bb:cc` al commutador |
    | 5 | Hi ha **dos** servidors DHCP, i guanya el fals | Ofertes de `.1` i de `.66`. El client demana la del `.66`, que es posa com a passarel·la i DNS | Seguretat. Pot ser un encaminador que algú ha portat de casa… o un atac |
    | 6 | La xarxa va bé i el servidor triga 3 s | Salutació en 4 ms i `http.time` de 3,1 a 3,3 s | L'aplicació o la base de dades |

    Al 5, «alguns equips sí»: són els que ja tenien adreça i encara no l'han renovada.

## Repte

Al cas 5, què podria veure el `.66` del trànsit dels equips que hi han picat? Què no podria veure, i gràcies a què?

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Diagnòstic correcte | 40 % |
| **La línia que ho demostra** | 40 % |
| Diu què faria després i a qui ho passa | 20 % |
