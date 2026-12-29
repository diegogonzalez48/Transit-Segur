"""Peces per fabricar captures inventades amb Scapy (python3-scapy). No envia res a la xarxa: només escriu fitxers."""
import random, struct
from scapy.all import ARP, BOOTP, DHCP, DNS, DNSQR, DNSRR, ICMP, IP, TCP, UDP, Ether, Raw, wrpcap

MAC = {'10.10.20.1': '02:00:00:00:20:01', '10.10.10.11': '02:00:00:00:10:11', '10.10.10.10': '02:00:00:00:10:10'}
TOTS = 'ff:ff:ff:ff:ff:ff'


def mac(ip):
    if ip in MAC:
        return MAC[ip]
    a = [int(x) for x in ip.split('.')]
    return MAC['10.10.20.1'] if a[0] != 10 else f'02:00:00:{a[1]:02x}:{a[2]:02x}:{a[3]:02x}'


class Captura:
    def __init__(self, inici=1801558800.0, llavor=1):          # 2 de febrer de 2027, 09:00 UTC
        self.t, self.p, self.r = inici, [], random.Random(llavor)

    def posa(self, p, mes=0.0005, a=None):
        if a is None:
            self.t += mes
            a = self.t
        p.time = a
        self.p.append(p)

    def desa(self, cami):
        self.p.sort(key=lambda p: p.time)
        wrpcap(str(cami), self.p)

    def ip(self, o, d, **k):
        return Ether(src=mac(o), dst=mac(d)) / IP(src=o, dst=d, id=self.r.randint(1, 65000), ttl=64, **k)

    def arp(self, qui, busca, respon=None):
        self.posa(Ether(src=mac(qui), dst=TOTS) / ARP(op=1, hwsrc=mac(qui), psrc=qui, pdst=busca), .01)
        for m in ([mac(busca)] if respon is None else respon):
            self.posa(Ether(src=m, dst=mac(qui)) / ARP(op=2, hwsrc=m, psrc=busca, hwdst=mac(qui), pdst=qui), .0006)

    def dns(self, client, nom, resposta='10.10.10.11', tipus='A', servidor='10.10.10.10', respon=True, triga=.002):
        i, sp = self.r.randint(1, 65000), self.r.randint(30000, 60000)
        q = DNSQR(qname=nom, qtype=tipus)
        self.posa(self.ip(client, servidor) / UDP(sport=sp, dport=53) / DNS(id=i, rd=1, qd=q), .01)
        if respon:
            an = DNSRR(rrname=nom, type=tipus, ttl=60, rdata=resposta) if resposta else None
            self.posa(self.ip(servidor, client) / UDP(sport=53, dport=sp) / DNS(id=i, qr=1, rd=1, ra=1, rcode=0 if an else 3, qd=q, an=an), triga)

    def tcp(self, c, s, port, dialeg=(), sp=None, rtt=.004, tanca=True):
        """dialeg: llista de (qui, dades, espera). qui: 'c' o 's'."""
        sp = sp or self.r.randint(30000, 60000)
        a, b = self.r.randint(10**6, 10**9), self.r.randint(10**6, 10**9)
        op = [('MSS', 1460), ('SAckOK', b''), ('NOP', None), ('WScale', 7)]
        T = lambda qui, fl, **k: (self.ip(c, s) / TCP(sport=sp, dport=port, flags=fl, seq=a, ack=b if fl != 'S' else 0, window=64240, **k)) if qui == 'c' else (self.ip(s, c) / TCP(sport=port, dport=sp, flags=fl, seq=b, ack=a, window=65160, **k))
        self.posa(T('c', 'S', options=op), .01); a += 1
        self.posa(T('s', 'SA', options=op), rtt); b += 1
        self.posa(T('c', 'A'), .0002)
        for qui, dades, espera in dialeg:
            for i in range(0, len(dades), 1460):
                tros = dades[i:i + 1460]
                self.posa(T(qui, 'PA') / Raw(tros), espera if i == 0 else .0001)
                if qui == 'c': a += len(tros)
                else: b += len(tros)
            self.posa(T('s' if qui == 'c' else 'c', 'A'), rtt / 2)
        if tanca:
            self.posa(T('c', 'FA'), .001); a += 1
            self.posa(T('s', 'FA'), rtt); b += 1
            self.posa(T('c', 'A'), .0002)

    def syn(self, c, s, port, resposta=None, repeteix=0):
        sp, a = self.r.randint(30000, 60000), self.r.randint(10**6, 10**9)
        espera = 1.0
        for i in range(repeteix + 1):
            self.posa(self.ip(c, s) / TCP(sport=sp, dport=port, flags='S', seq=a, window=64240, options=[('MSS', 1460)]), .01 if i == 0 else espera)
            espera *= 2 if i else 1
        if resposta == 'RA':
            self.posa(self.ip(s, c) / TCP(sport=port, dport=sp, flags='RA', seq=0, ack=a + 1, window=0), .0008)
        elif resposta == 'SA':
            self.posa(self.ip(s, c) / TCP(sport=port, dport=sp, flags='SA', seq=9, ack=a + 1, window=65160, options=[('MSS', 1460)]), .0008)
            self.posa(self.ip(c, s) / TCP(sport=sp, dport=port, flags='R', seq=a + 1, window=0), .0002)


def client_hello(nom, r):
    """Primer missatge de TLS 1.2/1.3, mínim però correcte, amb el nom del servidor en clar (SNI)."""
    n = nom.encode()
    sni = struct.pack('!HHHBH', 0, len(n) + 5, len(n) + 3, 0, len(n)) + n
    ext = sni + bytes.fromhex('002b0003020304') + bytes.fromhex('000a00040002001d')
    cos = b'\x03\x03' + r.randbytes(32) + b'\x00' + bytes.fromhex('0004130113 02'.replace(' ', '')) + b'\x01\x00' + struct.pack('!H', len(ext)) + ext
    return b'\x16\x03\x01' + struct.pack('!H', len(cos) + 4) + b'\x01' + struct.pack('!I', len(cos))[1:] + cos


def dada_tls(n, r):
    return b'\x17\x03\x03' + struct.pack('!H', n) + r.randbytes(n)


def http(ruta, host, extra=''):
    return f'GET {ruta} HTTP/1.1\r\nHost: {host}\r\nUser-Agent: curl/8.18\r\n{extra}\r\n'.encode()


def http_ok(cos, tipus='text/html'):
    return f'HTTP/1.1 200 OK\r\nServer: nginx\r\nContent-Type: {tipus}\r\nContent-Length: {len(cos)}\r\n\r\n'.encode() + cos
