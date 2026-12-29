# L5 · Senyals d'un intrús

!!! abstract "En 1 minut"
    No cal llegir el contingut. Els programes dolents tenen **formes** que les persones no tenen: massa ports, massa puntuals o noms massa llargs.

Per seguir la lliçó, fes la captura del grup 0:

```bash
sudo apt install python3-scapy
python3 exemples/lab2/genera.py 0 grup0.pcap
```

## 1. Massa ports: l'escaneig

```bash
tshark -r grup0.pcap -Y 'tcp.flags.syn==1 && tcp.flags.ack==0' -T fields -e ip.src -e ip.dst -e tcp.dstport \
  | sort -u | cut -f1,2 | uniq -c | sort -rn | head -3
```

Compta **ports diferents** per parella d'equips. Una persona en fa servir dos o tres. Mil és un escaneig.

Els que han contestat són el que ell ara sap:

```bash
tshark -r grup0.pcap -Y 'tcp.flags.syn==1 && tcp.flags.ack==1 && ip.src==VICTIMA && ip.dst==EQUIP' -T fields -e tcp.srcport
```

## 2. Massa puntual: la balisa

Un programa de control remot **truca a casa** a intervals regulars.

```bash
tshark -r grup0.pcap -Y 'tls.handshake.type==1 && ip.src==EQUIP && !(ip.dst==10.0.0.0/8)' \
  -T fields -e frame.time_relative -e ip.dst -e tls.handshake.extensions_server_name | head
```

Resta cada hora de l'anterior. Sempre el mateix, amb una mica de variació? Una persona no navega així. **Compte**: actualitzacions, monitoratge i xats també ho fan. La puntualitat és una pista; el destí i la resta d'indicis decideixen.

## 3. Noms massa llargs: el túnel DNS

Gairebé cap tallafocs bloqueja el DNS. Per això es fan servir les preguntes per **treure dades**:

```text
0000.1bb1694e31a0c47709ff46c3b690958c5738cfeeaad91c3adc2b.estadistiques.example
0001.527415c151d622cedb53e5d06cfa41763bbca6eefdf0328da2f1.estadistiques.example
```

```bash
tshark -r grup0.pcap -Y 'dns.flags.response==0 && dns.qry.name.len > 50' -T fields -e ip.src -e dns.qry.name | head -3
```

| Senyal | Normal | Túnel |
| --- | --- | --- |
| Llargada | `web.empresa.lab` | 60 lletres o més |
| Varietat | Els mateixos noms | Cap de repetit |
| Tipus | A, AAAA | Sovint TXT |
| Destí | El DNS de l'empresa, que ho reenvia | El mateix: **no es veu al tallafocs** |

Que els equips només puguin preguntar al **vostre** DNS, i mirar-ne el registre, no ho atura però ho ensenya.

## 4. ARP amb dues respostes

Dos equips que diuen «aquesta IP és meva» poden ser una errada de configuració o algú **posant-se al mig**:

```text
2  10.10.20.30 is at 02:00:00:0a:14:1e
3  10.10.20.30 is at 02:00:00:aa:bb:cc
```

Si la IP és la de la **passarel·la**, pensa malament. La defensa (DAI i *DHCP snooping*) és a C037 A4.

## De l'indici a la conclusió

!!! tip "Tres fonts abans d'acusar"
    Una forma estranya és una **pregunta**. Contrasta-la amb el registre del tallafocs i amb l'equip mateix. L'escaneig pot ser el programa d'inventari del company.

I si es confirma, no apaguis l'equip: [Incidents segurs, L2](https://diegogonzalez48.github.io/Incidents-Segurs/l2-primera-hora/).

Mirar-ho a mà no escala: **Suricata** i **Zeek** fan aquestes comptes tot el dia (C037 A6). Ara saps què miren.

## Comprova què has après

??? question "Un equip es connecta a 203.0.113.20 cada 300 segons exactes, dia i nit. Què fas?"
    Esbrinar quin programa és i de qui és l'adreça. Pot ser l'antivirus. Si ningú ho reconeix, aïllar i investigar.

??? question "Per què buscar noms de DNS llargs i no una llista de dominis dolents?"
    La llista només té els coneguts, i un domini nou costa pocs euros. La forma és molt més difícil d'amagar: si fa els noms curts, triga molt més.
