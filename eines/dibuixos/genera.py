"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def arbre():
    d = Dibuix("arbre-no-va", 496, "«No va»: fins on ha arribat?",
        "Quatre preguntes en ordre: hi ha resposta d'ARP, de DNS, què respon al SYN i quant triga. Cada no porta a una causa diferent. Si tot respon, el problema és del programa.")
    def q(y, n, t, s): d.caixa(28, y, 330, 54, TEAL_C, TEAL, 9, 1.8); d.numero(54, y + 27, n); d.text(78, y + 24, t, 15, TEAL, "start", 700); d.text(78, y + 43, s, 13, anc="start", mono=True)
    def r(y, t, s, c, et, y0=None): d.linia([(362, y0 or y), (420, y0 or y), (420, y), (466, y)] if y0 else [(362, y), (466, y)], C[c][0], 2.8, fletxa=True); d.text(442, y - 7, et, 13, C[c][0], pes=700); d.caixa(470, y - 24, 302, 48, C[c][1], C[c][0], 8, 1.6); d.text(484, y - 4, t, 14, C[c][0], "start", 700); d.text(484, y + 15, s, 13, anc="start")
    q(64, 1, "Hi ha resposta d'ARP?", "Who has 10.10.20.1?"); r(91, "Cable, VLAN o adreça", "no s'arriba ni a la passarel·la", "v", "no")
    q(144, 2, "Hi ha resposta de DNS?", "A web.empresa.lab"); r(171, "Servidor DNS o el camí", "prova-ho amb l'adreça", "v", "no")
    q(244, 3, "Què respon al SYN?", "55027 → 80 [SYN]"); r(241, "L'equip hi és, el servei no", "ningú no escolta en aquell port", "o", "RST", 271); r(301, "Tallafocs, equip apagat o ruta", "silenci i repeticions", "v", "res", 271)
    q(344, 4, "Triga?", "compara amb l'anada i tornada"); r(371, "El servidor o la xarxa", "petició o paquets lents?", "o", "sí")
    for a, b in ((118, 142), (198, 242), (298, 342)): d.linia([(80, a), (80, b)], TEAL, 2.8, fletxa=True); d.text(92, (a + b) / 2 + 6, "sí", 13, TEAL, "start", 700)
    d.nota(418, "Tot respon i de pressa? És un error del programa: mira'n el registre, no la xarxa.", "RST i silenci no són el mateix: el primer diu que l'equip hi és.")
    return d


def visita():
    d = Dibuix("visita-web", 526, "Els quatre actes d'una visita al web",
        "L'equip pregunta la MAC de la passarel·la amb ARP, l'adreça del web al DNS, fa la salutació TCP de tres passos amb el servidor web i envia la petició HTTP.")
    for x, n, ip, f, c in ((100, "pc", "10.10.20.45", d.pc, BLAU), (300, "Passarel·la", "10.10.20.1", d.encaminador, TEAL), (500, "DNS", "10.10.10.10", d.servidor, LILA), (700, "web", "10.10.10.11", d.servidor, TARONJA)): f(x, 92, c); d.text(x, 138, n, 15, pes=700); d.text(x, 156, ip, 13, SUAU, mono=True); d.linia([(x, 166), (x, 434)], VORA, 2, "5 5")
    def m(y, a, b, t, c): d.linia([(a + (4 if b > a else -4), y), (b - (4 if b > a else -4), y)], c, 2.6, fletxa=True); d.etiqueta((a + b) / 2, y - 1, t, c, FONS, 13)
    m(184, 100, 300, "qui té .1?", TEAL); m(210, 300, 100, "la té aquesta MAC", TEAL); m(246, 100, 500, "on és web.empresa.lab?", LILA); m(272, 500, 100, "10.10.10.11", LILA); m(308, 100, 700, "SYN", TARONJA); m(334, 700, 100, "SYN, ACK", TARONJA); m(360, 100, 700, "ACK", TARONJA); m(396, 100, 700, "GET /", BLAU); m(422, 700, 100, "200 OK", BLAU)
    for y, n, c in ((197, 1, TEAL), (259, 2, LILA), (334, 3, TARONJA), (409, 4, BLAU)): d.numero(48, y, n, c)
    d.nota(450, "1 · ARP: a qui dono el paquet?   2 · DNS: on viu?   3 · Salutació: hi ets?   4 · Petició: què vull", "Cap al DNS i el web, els paquets passen per la passarel·la: és la que té la MAC que s'ha preguntat.")
    return d


desa(visita, arbre)
