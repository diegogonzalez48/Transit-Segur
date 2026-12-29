#!/usr/bin/env python3
"""Torna a fer les captures de les lliçons i del lab 1 (trànsit inventat).  Ús: genera.py CARPETA"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from trames import *

PC, SRV, GW = '10.10.20.45', '10.10.10.11', '10.10.20.1'


def main(d):
    d.mkdir(parents=True, exist_ok=True)
    c = Captura(llavor=1)                                      # l1: una visita normal
    c.arp(PC, GW); c.dns(PC, 'web.empresa.lab')
    c.tcp(PC, SRV, 80, [('c', http('/', 'web.empresa.lab'), .001), ('s', http_ok(b'<h1>Hola</h1>' * 300), .012)])
    c.desa(d / 'normal.pcap')
    c = Captura(llavor=2)                                      # l4: el mateix, en clar i xifrat
    c.tcp(PC, SRV, 80, [('c', http('/privat', 'web.empresa.lab', 'Authorization: Basic bGFpYTpwcmltYXZlcmE=\r\n'), .001), ('s', http_ok(b'Nomines'), .01)])
    c.tcp(PC, SRV, 443, [('c', client_hello('web.empresa.lab', c.r), .001), ('s', dada_tls(1200, c.r), .01), ('c', dada_tls(180, c.r), .002), ('s', dada_tls(400, c.r), .01)])
    c.desa(d / 'clar-i-xifrat.pcap')
    # ---- lab 1
    c = Captura(llavor=11)
    for _ in range(3): c.dns(PC, 'web.empresa.lab', respon=False); c.t += 5
    c.desa(d / 'cas1.pcap')
    c = Captura(llavor=12); c.dns(PC, 'web.empresa.lab')
    for _ in range(3): c.syn(PC, SRV, 443, 'RA'); c.t += 1
    c.desa(d / 'cas2.pcap')
    c = Captura(llavor=13); c.dns(PC, 'web.empresa.lab'); c.syn(PC, SRV, 443, repeteix=4)
    c.desa(d / 'cas3.pcap')
    c = Captura(llavor=14)
    for _ in range(4): c.arp(PC, '10.10.20.30', ['02:00:00:0a:14:1e', '02:00:00:aa:bb:cc']); c.t += 8
    c.desa(d / 'cas4.pcap')
    c = Captura(llavor=15); m = mac(PC); x = 0x3903F326
    base = Ether(src=m, dst=TOTS) / IP(src='0.0.0.0', dst='255.255.255.255') / UDP(sport=68, dport=67) / BOOTP(chaddr=bytes.fromhex(m.replace(':', '')), xid=x, flags=0x8000)
    c.posa(base / DHCP(options=[('message-type', 'discover'), 'end']))
    for srv, gw, adr, t in (('10.10.20.66', '10.10.20.66', '10.10.20.201', .002), (GW, GW, '10.10.20.45', .009)):
        c.posa(Ether(src=mac(srv), dst=TOTS) / IP(src=srv, dst='255.255.255.255') / UDP(sport=67, dport=68) / BOOTP(op=2, yiaddr=adr, siaddr=srv, chaddr=bytes.fromhex(m.replace(':', '')), xid=x, flags=0x8000)
               / DHCP(options=[('message-type', 'offer'), ('server_id', srv), ('lease_time', 3600), ('subnet_mask', '255.255.255.0'), ('router', gw), ('name_server', gw), 'end']), t)
    c.posa(base / DHCP(options=[('message-type', 'request'), ('server_id', '10.10.20.66'), ('requested_addr', '10.10.20.201'), 'end']))
    c.desa(d / 'cas5.pcap')
    c = Captura(llavor=16)
    for i in range(3):
        c.dns(PC, 'erp.empresa.lab'); c.tcp(PC, SRV, 80, [('c', http(f'/factures?mes={i + 1}', 'erp.empresa.lab'), .001), ('s', http_ok(b'x' * 9000), 3.1 + i / 10)])
    c.desa(d / 'cas6.pcap')


if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    main(pathlib.Path(sys.argv[1]))
