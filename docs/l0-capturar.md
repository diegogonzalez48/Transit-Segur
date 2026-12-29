# L0 · Capturar amb permís

!!! abstract "En 1 minut"
    Una captura pot portar contrasenyes i converses. Es fa amb permís, amb un motiu, **filtrant** i esborrant després.

## Es pot?

| Situació | |
| --- | --- |
| El teu equip, a casa teva | ✔ |
| El laboratori aïllat de l'aula | ✔ |
| La xarxa de l'empresa, amb encàrrec per escrit i dins de la política que els treballadors coneixen | ✔, amb límits |
| La xarxa de l'empresa, «per veure què passa» | ✘ |
| La Wi-Fi de l'institut o d'un bar | ✘ |

Interceptar comunicacions d'altres sense permís pot ser **delicte**. «Era per aprendre» no és una excepció.

## On t'has de posar

En una xarxa amb commutadors només veus **el teu** trànsit i el que va a tothom. Per veure el d'un altre:

- Capturar **a l'equip** afectat: gairebé sempre és el més fàcil.
- Capturar al tallafocs: hi passa tot el que surt.
- Un **port mirall** (SPAN) al commutador: es fa a C038 A4.

!!! tip "Capturar als dos extrems"
    Si al client surt el paquet i al servidor no arriba, el problema és **al mig**. Amb una sola captura no ho pots saber.

## Fer-ho bé

```bash
ip -br link                                                  # quina targeta?
sudo tcpdump -i eth0 -w prova.pcap 'host 10.10.10.11 and port 443'
```

Per deixar-ho hores sense omplir el disc, deu fitxers de 100 MB que van rodant:

```bash
sudo tcpdump -i eth0 -w volta.pcap -C 100 -W 10 'host 10.10.10.11'
```

- **Captura amb `tcpdump`** i **analitza amb Wireshark** com a usuari normal. Wireshark té centenars d'analitzadors i de tant en tant se n'hi troba una fallada: no l'executis com a administrador.
- `-s 128` desa només el principi de cada paquet: per diagnosticar n'hi ha prou, i no guardes continguts.

!!! danger "🔒 Una captura és una dada delicada"
    Pot portar dades personals, galetes i contrasenyes. No la pugis a un xat, a un fòrum ni a una eina web d'anàlisi. Xifra-la, posa-hi data d'esborrat i, si és una prova, [empremta i custòdia](https://diegogonzalez48.github.io/Incidents-Segurs/l3-proves/).

## Comprova què has après

??? question "Captures al teu portàtil i no veus el trànsit entre dos servidors. Per què?"
    El commutador només envia a cada port el que hi va. Has de capturar en un dels dos, al tallafocs o amb un port mirall.

??? question "Per què filtrar en capturar i no després?"
    Menys disc, menys pèrdua de paquets i, sobretot, no guardes dades de gent que no hi té res a veure.
