# Lab 2 · Una hora d'oficina

**2 hores, en parelles.** El proveïdor avisa: «des de la vostra xarxa surt trànsit estrany». Tens una hora de captura al tallafocs, amb uns quants equips treballant amb normalitat. **Un no.**

## Preparació

Cada grup té una captura diferent. Canvia el `3`:

```bash
sudo apt install python3-scapy
python3 exemples/lab2/genera.py 3 grup3.pcap
cp exemples/lab2/respostes.txt meves.txt
```

## Part A · Què hi ha? (20 min)

Sense filtrar encara: quants paquets, quins equips i quins destins de **fora**. Escriu una hipòtesi abans de continuar.

## Part B · Investiga (70 min)

| Clau | Pregunta |
| --- | --- |
| `equip` | Quin equip està compromès? |
| `victima` | Quin servidor intern ha escanejat? |
| `oberts` | Quins ports hi ha trobat oberts? (`22,80,443`) |
| `desti` | A quina adreça de fora truca? |
| `nom` | Amb quin nom de web? |
| `cada` | Cada quants segons, aproximadament? (30, 45, 60 o 90) |
| `domini` | Per quin domini treu dades amb DNS? |
| `consultes` | Quantes preguntes de DNS ha fet per treure-les? |
| `usuari_ftp` | Un altre problema, d'un altre equip: qui envia la contrasenya en clar? |

```bash
python3 exemples/lab2/comprova.py 3 meves.txt
```

??? tip "Pista 1: per on començo"
    `tshark -r grup3.pcap -q -z endpoints,ip`. Quina adreça hi ha que no sigui `10.`?

??? tip "Pista 2: les ordres"
    Són a la [L5](../l5-intrus.md), una per senyal.

??? tip "Pista 3: l'interval"
    ```bash
    tshark -r grup3.pcap -Y 'tls.handshake.type==1 && ip.dst==DESTI' -T fields -e frame.time_relative \
      | awk 'NR>1 {printf "%.0f\n", $1-a} {a=$1}' | sort -n | uniq -c
    ```

## Part C · Explica-ho (30 min)

1. Una **cronologia** de sis línies, amb hores. L'escaneig, la balisa i el túnel: què va començar primer?
2. Quantes dades han pogut sortir pel DNS? Fes el càlcul.
3. Tres accions, en ordre.

??? success "Orientacions"
    1. La balisa és des del principi: l'equip **ja estava compromès** abans de la captura. L'escaneig comença als 15 minuts i el túnel, passats els 33. És l'ordre típic: hi soc, què hi ha, m'ho emporto.
    2. Cada pregunta porta 52 xifres hexadecimals, que són 26 bytes. Amb 100 preguntes, 2,6 kB. Poc, però prou per a unes quantes contrasenyes.
    3. Aïllar l'equip sense apagar-lo. Buscar el domini i l'adreça als registres **de tota la xarxa**: n'hi ha més? Revisar el servidor escanejat i canviar la contrasenya de l'FTP. Després, [Incidents segurs](https://diegogonzalez48.github.io/Incidents-Segurs/).

## Rúbrica (proposta)

| Aspecte | Pes |
| --- | --- |
| Respostes de la part B | 45 % |
| Ordres apuntades, que un altre pugui repetir | 20 % |
| Cronologia i càlcul | 20 % |
| Accions en un ordre raonable | 15 % |

!!! note "Per al docent"
    El generador és públic i dona les respostes a qui el sàpiga llegir. Per avaluar, reparteix només els `.pcap` amb números de grup que no coneguin, i demana les ordres.
