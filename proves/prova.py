"""Prova les captures amb tshark: les mateixes ordres que surten a les lliçons.  Ús: python3 proves/prova.py"""
import collections, pathlib, statistics, subprocess, sys, tempfile

arrel = pathlib.Path(__file__).resolve().parent.parent
sys.path[:0] = [str(arrel / 'exemples'), str(arrel / 'exemples/lab2')]
from genera import genera
C, T = arrel / 'exemples/captures', pathlib.Path(tempfile.mkdtemp())
n = 0


def be(cond, text):
    global n
    if not cond: sys.exit(f'FALLA · {text}')
    n += 1; print(f'BÉ {n} · {text}')


def t(f, filtre, *camps):
    a = ['tshark', '-r', str(f), '-Y', filtre] + (['-T', 'fields'] + [x for c in camps for x in ('-e', c)] if camps else [])
    r = subprocess.run(a, capture_output=True, text=True)
    if r.returncode: sys.exit(f'tshark: {r.stderr}')
    return [l.split('\t') for l in r.stdout.splitlines()]


subprocess.run([sys.executable, str(C / 'genera.py'), str(T)], check=True)
be(all((T / f.name).read_bytes() == f.read_bytes() for f in C.glob('*.pcap')), 'les captures del repositori són les que fa el generador')
C = T            # a Ubuntu 26.04, AppArmor només deixa que tshark llegeixi a /tmp
be(not any(t(f, 'tcp.checksum.status == 0 || _ws.malformed') for f in C.glob('*.pcap')), 'cap trama mal feta')
be(len(t(C / 'normal.pcap', 'tcp.flags.syn == 1')) == 2 and len(t(C / 'normal.pcap', 'http')) == 2, 'normal: salutació i HTTP')
be(t(C / 'clar-i-xifrat.pcap', 'http.authbasic', 'http.authbasic') == [['laia:primavera']], 'en clar: es llegeix la contrasenya')
be(t(C / 'clar-i-xifrat.pcap', 'tls.handshake.type == 1', 'tls.handshake.extensions_server_name') == [['web.empresa.lab']], 'xifrat: el nom es veu')
be(len(t(C / 'cas1.pcap', 'dns.flags.response == 0')) == 3 and not t(C / 'cas1.pcap', 'dns.flags.response == 1'), 'cas 1: DNS sense resposta')
be(len(t(C / 'cas2.pcap', 'tcp.flags.reset == 1')) == 3, 'cas 2: port tancat')
be(len(t(C / 'cas3.pcap', 'tcp.analysis.retransmission')) == 4 and not t(C / 'cas3.pcap', 'tcp.flags.ack == 1'), 'cas 3: silenci')
be(bool(t(C / 'cas4.pcap', 'arp.duplicate-address-detected')), 'cas 4: adreça duplicada')
be({x[0] for x in t(C / 'cas5.pcap', 'dhcp.option.dhcp == 2', 'dhcp.option.dhcp_server_id')} == {'10.10.20.1', '10.10.20.66'}, 'cas 5: dos servidors DHCP')
be(all(float(x[0]) > 3 for x in t(C / 'cas6.pcap', 'http.response', 'http.time')) and all(float(x[0]) < .01 for x in t(C / 'cas6.pcap', 'tcp.flags.syn==1 && tcp.flags.ack==1', 'tcp.time_delta')), 'cas 6: xarxa ràpida, servidor lent')
for g in (1, 2, 3):
    f = T / f'g{g}.pcap'; bo = genera(str(g), f)
    ex = collections.Counter(tuple(x) for x in t(f, 'tcp.flags.syn==1 && tcp.flags.ack==0', 'ip.src', 'ip.dst', 'tcp.dstport'))
    parelles = collections.Counter(k[:2] for k in ex)
    (eq, vic), _ = parelles.most_common(1)[0]
    ob = ','.join(sorted((x[0] for x in t(f, f'tcp.flags.syn==1 && tcp.flags.ack==1 && ip.src=={vic} && ip.dst=={eq}', 'tcp.srcport')), key=int))
    hores = [(float(a), b, s) for a, b, s in t(f, f'tls.handshake.type==1 && ip.src=={eq} && !(ip.dst==10.0.0.0/8)', 'frame.time_epoch', 'ip.dst', 'tls.handshake.extensions_server_name')]
    dif = statistics.median(b[0] - a[0] for a, b in zip(hores, hores[1:]))
    llargs = t(f, 'dns.flags.response==0 && dns.qry.name.len > 50', 'ip.src', 'dns.qry.name')
    meu = {'equip': eq, 'desti': hores[0][1], 'cada': str(min((30, 45, 60, 90), key=lambda x: abs(x - dif))), 'nom': hores[0][2], 'victima': vic, 'oberts': ob,
           'domini': '.'.join(llargs[0][1].split('.')[-2:]), 'consultes': str(len(llargs)), 'usuari_ftp': t(f, 'ftp.request.command == "USER"', 'ftp.request.arg')[0][0]}
    be(meu == bo, f'lab 2, grup {g}: es resol només amb tshark')
print(f'{n} de 14')
