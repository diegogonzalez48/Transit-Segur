# L1 · Una visita al web

!!! abstract "En 1 minut"
    Per reconèixer el que és estrany has de saber com és el que és normal. Una pàgina web són quatre actes: **ARP, DNS, salutació i petició**.

```bash
tshark -r exemples/captures/normal.pcap
```

O obre-la amb Wireshark. Retallat:

```text
 1 0.0000 02:00:00:0a:14:2d → Broadcast    ARP  Who has 10.10.20.1? Tell 10.10.20.45
 2 0.0006 02:00:00:00:20:01 → …            ARP  10.10.20.1 is at 02:00:00:00:20:01
 3 0.0106 10.10.20.45 → 10.10.10.10        DNS  Standard query A web.empresa.lab
 4 0.0126 10.10.10.10 → 10.10.20.45        DNS  Standard query response A 10.10.10.11
 5 0.0226 10.10.20.45 → 10.10.10.11        TCP  55027 → 80 [SYN]
 6 0.0266 10.10.10.11 → 10.10.20.45        TCP  80 → 55027 [SYN, ACK]
 7 0.0268 10.10.20.45 → 10.10.10.11        TCP  55027 → 80 [ACK]
 8 0.0278 10.10.20.45 → 10.10.10.11        HTTP GET / HTTP/1.1
12 0.0420 10.10.10.11 → 10.10.20.45        HTTP HTTP/1.1 200 OK  (text/html)
```

## Els quatre actes

[![ARP, DNS, salutació TCP i petició HTTP entre l'equip, la passarel·la, el DNS i el web](assets/images/visita-web.svg){ width="800" loading=lazy }](assets/images/visita-web.svg)

| Línies | Què passa | Pregunta |
| --- | --- | --- |
| 1–2 | **ARP**: quina adreça física té la passarel·la? | A qui dono el paquet? |
| 3–4 | **DNS**: quina IP té aquest nom? | On viu? |
| 5–7 | **Salutació** de tres passos | Hi ets? |
| 8–12 | Petició i resposta | Què vull? |

Fixa't que l'ordinador (`10.10.20.x`) pregunta per la **passarel·la**, no pel servidor (`10.10.10.x`): són xarxes diferents.

## Les banderes de TCP

| Bandera | Diu |
| --- | --- |
| `SYN` | Vull parlar |
| `SYN, ACK` | D'acord, t'escolto |
| `ACK` | Rebut |
| `FIN` | He acabat |
| `RST` | **No.** O bé: talla ara mateix |

## El temps diu molt

El temps entre el SYN (5) i el SYN-ACK (6) és **l'anada i tornada**: 4 ms. El temps entre la petició (8) i la resposta (10) és anada i tornada **més el que ha trigat a pensar**: 14 ms.

Aquesta resta, a la [L3](l3-no-va.md), resol la meitat de les discussions entre xarxes i sistemes.

## A Wireshark

1. **Estadístiques → Converses**: qui parla amb qui i quant.
2. Botó dret en un paquet → **Segueix → Flux TCP**: la conversa sencera.
3. **Visualitza → Format de l'hora → Segons des del paquet anterior**: els forats salten a la vista.

## Prova-ho

Captura la teva pròpia visita a un web i troba els quatre actes. Segurament l'ARP i el DNS no hi són: per què?

??? success "Resposta"
    Perquè l'equip ja els tenia a la memòria. Buida-les i torna-hi: `sudo ip neigh flush all` i `resolvectl flush-caches`. O el navegador fa el DNS xifrat per HTTPS, i llavors no el veuràs.

## Comprova què has après

??? question "Veus SYN i SYN-ACK i cap ACK. Què vol dir?"
    El client no ha completat la salutació. Pot haver caigut, pot haver-hi un problema de tornada… o és algú mirant quins ports hi ha oberts: [L5](l5-intrus.md).
