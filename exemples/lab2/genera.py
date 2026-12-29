#!/usr/bin/env python3
"""Captura del lab 2: una hora d'oficina amb un equip compromès. Cada grup en té una de diferent.
Ús: genera.py GRUP sortida.pcap     (cal python3-scapy; tot és inventat)"""
import pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from trames import *


def genera(grup, cami):
    r = random.Random(f'transit-{grup}')
    c = Captura(llavor=f'c-{grup}')
    t0 = c.t
    dolent, fora, cada = f'10.10.20.{r.randint(20, 90)}', f'203.0.113.{r.randint(10, 240)}', r.choice([30, 45, 60, 90])
    victima, oberts = f'10.10.10.{r.randint(12, 30)}', sorted(r.sample([22, 80, 139, 443, 445, 3306, 5432], 3))
    domini, sni = r.choice(['telemetria', 'estadistiques', 'metriques']) + '.example', r.choice(['cdn-sync', 'actualitza', 'fonts-web']) + '.example'
    usuari, nconsultes = r.choice(['copies', 'escaner', 'magatzem']), r.randint(60, 140)
    pcs = [f'10.10.20.{n}' for n in r.sample(range(100, 180), 6)]
    for _ in range(90):                                         # l'oficina
        c.t = t0 + r.uniform(0, 3500); pc = r.choice(pcs + [dolent])
        nom = r.choice(['web', 'erp', 'correu']) + '.empresa.lab'
        c.dns(pc, nom)
        c.tcp(pc, '10.10.10.11', 443, [('c', client_hello(nom, c.r), .001), ('s', dada_tls(r.randint(300, 4000), c.r), .02)])
    for i in range(3500 // cada):                               # truca a casa, amb una mica d'atzar
        c.t = t0 + 20 + i * cada + r.uniform(-1, 1)
        c.tcp(dolent, fora, 443, [('c', client_hello(sni, c.r), .001), ('s', dada_tls(120, c.r), .03)], rtt=.03)
    c.t = t0 + 900                                              # mira quins ports té oberts un servidor
    ports = sorted({*range(1, 1025), 3306, 3389, 5432, 8080}); r.shuffle(ports)
    for p in ports:
        c.syn(dolent, victima, p, 'SA' if p in oberts else 'RA')
    c.t = t0 + 1500                                             # un programa vell amb la contrasenya en clar
    c.tcp(r.choice(pcs), '10.10.10.11', 21, [('s', b'220 FTP\r\n', .01), ('c', f'USER {usuari}\r\n'.encode(), .01), ('s', b'331 Contrasenya\r\n', .01),
                                             ('c', b'PASS Tardor2026\r\n', .01), ('s', b'230 Endavant\r\n', .01)])
    c.t = t0 + 2000                                             # treu dades dins de les preguntes de DNS
    for i in range(nconsultes):
        c.t += r.uniform(.5, 3)
        c.dns(dolent, f'{i:04x}.' + c.r.randbytes(26).hex() + '.' + domini, 'ok', 'TXT', triga=.02)
    c.desa(cami)
    return {'equip': dolent, 'desti': fora, 'cada': str(cada), 'nom': sni, 'victima': victima, 'oberts': ','.join(map(str, oberts)),
            'domini': domini, 'consultes': str(nconsultes), 'usuari_ftp': usuari}


if __name__ == '__main__':
    if len(sys.argv) != 3: sys.exit(__doc__)
    genera(sys.argv[1], sys.argv[2]); print(f'Captura del grup {sys.argv[1]}: {sys.argv[2]}')
