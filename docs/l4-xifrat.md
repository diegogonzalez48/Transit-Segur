# L4 · Què es veu si va xifrat

!!! abstract "En 1 minut"
    TLS amaga **què** dius. No amaga **amb qui** parles, **quan** ni **quant**. Per a qui defensa és una sort. Per a la privacitat, un límit.

## En clar i xifrat, de costat

```bash
tshark -r exemples/captures/clar-i-xifrat.pcap -Y 'http.authbasic || tls.handshake.type==1' \
  -T fields -e ip.src -e http.authbasic -e tls.handshake.extensions_server_name
```

```text
10.10.20.45   laia:primavera
10.10.20.45                    web.empresa.lab
```

La primera connexió regala usuari i contrasenya. La segona només diu a quin web va.

!!! danger "🔒 Basic no és xifrar"
    A la capçalera hi ha `bGFpYTpwcmltYXZlcmE=`. És Base64: una altra manera d'**escriure**, no un xifratge. Qualsevol ho desfà, i Wireshark ho fa sol.

## Què es veu

| Es veu | No es veu |
| --- | --- |
| Adreces IP i ports | L'adreça sencera (`/factures?mes=1`) |
| El **nom** del web, gairebé sempre (SNI) | Usuari, contrasenya, galetes |
| Quan, cada quant i quants bytes | El contingut |
| La consulta de DNS, si no va xifrada | Amb TLS 1.3, tampoc el certificat |

Això va canviant: el DNS sobre HTTPS amaga les consultes, i l'**ECH** xifra també el nom del web. Cada cop s'ha de mirar més **a l'equip** i menys al cable.

## Els que encara van en clar

Busca'ls a la xarxa de l'empresa, amb permís:

| Protocol | Substitut |
| --- | --- |
| FTP, Telnet | SFTP, SSH |
| HTTP | HTTPS |
| SNMP v1 i v2c | SNMPv3 |
| LDAP (389, sense TLS) | LDAPS o StartTLS |
| POP3, IMAP, SMTP sense TLS | 995, 993, 465 |

```bash
tshark -r captura.pcap -Y 'ftp.request.command == "PASS" || telnet || http.authbasic || snmp.version < 3'
```

Si en trobes una, la contrasenya **ja s'ha de canviar**: l'has vista tu i l'ha pogut veure un altre.

## Desxifrar el que és teu

Per depurar un programa **teu**, el navegador o `curl` poden escriure les claus de sessió en un fitxer:

```bash
SSLKEYLOGFILE=$PWD/claus.txt curl https://web.empresa.lab/
```

I a Wireshark: **Preferències → Protocols → TLS → (Pre)-Master-Secret log**. Aquell fitxer obre tota la captura: esborra'l en acabar.

## Comprova què has après

??? question "Pots saber si un empleat ha llegit el correu personal?"
    Pots veure que s'ha connectat a un proveïdor de correu i quanta estona, no el contingut. I abans de mirar-ho, cal que la política ho prevegi i que hi hagi un motiu: és vigilància d'una persona.

??? question "Tot el trànsit d'un equip va xifrat. Com pots sospitar-ne?"
    Pel **ritme**: connexions idèntiques cada 60 segons, també a la nit. És la lliçó següent.
