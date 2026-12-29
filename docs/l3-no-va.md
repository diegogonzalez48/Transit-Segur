# L3 · «No va»

!!! abstract "En 1 minut"
    Cada avaria deixa una forma diferent al trànsit. La pregunta no és «què falla?», sinó «**fins on ha arribat?**».

## L'arbre

```text
Hi ha resposta d'ARP? ─ no ─► cable, VLAN o adreça equivocada
   │ sí
Hi ha resposta de DNS? ─ no ─► servidor DNS o camí fins a ell
   │ sí
Resposta al SYN?
   ├─ RST ─────────► l'equip hi és; el servei NO escolta
   ├─ res ─────────► tallafocs, equip apagat o ruta
   └─ SYN-ACK
        │
Triga la resposta?  ─ sí ─► compara amb l'anada i tornada
        │ no
És un error del programa: mira'n el registre
```

## RST i silenci no són el mateix

| | RST de seguida | Silenci i repeticions |
| --- | --- | --- |
| L'usuari veu | «Connexió rebutjada», a l'instant | «Temps esgotat», al cap d'una bona estona |
| Vol dir | He arribat a l'equip i **allà no hi ha ningú** | **Ningú contesta** |
| Culpable probable | El servei: aturat o en un altre port | Tallafocs que descarta, o equip apagat |

El silenci té una forma inconfusible, cada cop el doble d'espera:

```text
3  0.012 → 443 [SYN]
4  1.012 [TCP Retransmission] → 443 [SYN]
5  3.012 [TCP Retransmission] → 443 [SYN]
6  7.012 [TCP Retransmission] → 443 [SYN]
```

## Lent: xarxa o servidor?

Dues mesures:

```bash
F=exemples/captures/cas6.pcap
tshark -r $F -Y 'tcp.flags.syn==1 && tcp.flags.ack==1' -T fields -e tcp.time_delta     # anada i tornada
tshark -r $F -Y http.response -T fields -e http.time                                   # resposta completa
```

```text
0.004000000          3.102599000
0.004000000          3.202600000
0.004000000          3.302599000
```

4 mil·lisegons de xarxa, **3 segons** de servidor. No és la xarxa. Amb aquestes dues columnes s'acaba la discussió.

| Si… | Mira |
| --- | --- |
| Anada i tornada gran | Distància, Wi-Fi, VPN, enllaç ple |
| Anada i tornada petita, resposta gran | Aplicació o base de dades |
| Moltes retransmissions | Pèrdues: cable, Wi-Fi, port saturat |
| `TCP Zero Window` | Qui **rep** no dona l'abast |

!!! tip "Les línies negres no sempre són dolentes"
    Wireshark marca en negre i vermell coses que passen cada dia. Una retransmissió de cada mil no és res. I un `RST` al final d'una connexió que ha anat bé, sovint tampoc.

## Comprova què has après

??? question "El ping va i el web diu «temps esgotat». Què sospites?"
    Un tallafocs que deixa passar ICMP i descarta el port 443. Una captura ho confirma: SYN repetits sense resposta.

??? question "El programador diu que és la xarxa. L'anada i tornada és de 4 ms i la resposta triga 3 s. Què li ensenyes?"
    Les dues columnes. La petició va arribar en 2 ms i el servidor va estar 3 segons a contestar.
