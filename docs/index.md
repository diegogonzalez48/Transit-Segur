# Trànsit segur

«La xarxa va lenta.» Pot ser el DNS, el tallafocs, el servidor o el cable. Els registres expliquen el que cada programa **creu** que ha passat. El trànsit ensenya el que **ha passat**. CFGS ASIX, perfil professional en ciberseguretat. Curs 2026-27.

!!! abstract "En 1 minut"
    Aprendràs a llegir captures amb Wireshark i `tshark` per a dues feines: **arreglar** el que no va i **trobar** el que no hauria de ser-hi.

## Ruta d'aprenentatge

| Bloc | Lliçó | Aprendràs a… | Temps |
| --- | --- | --- | --- |
| 1 · Mirar | [L0 · Capturar amb permís](l0-capturar.md) | Capturar sense ficar-te en problemes | 45 min |
| | [L1 · Una visita al web](l1-visita.md) | Reconèixer el que és normal | 60 min |
| | [L2 · Trobar l'agulla](l2-filtres.md) | Filtrar i resumir | 60 min |
| 2 · Entendre | [L3 · «No va»](l3-no-va.md) | Dir de qui és la culpa | 60 min |
| | [L4 · Què es veu si va xifrat](l4-xifrat.md) | Saber què amaga TLS i què no | 45 min |
| | [L5 · Senyals d'un intrús](l5-intrus.md) | Reconèixer escaneigs, balises i túnels | 60 min |
| 3 · Laboratoris | [Lab 1 · Sis avaries](labs/lab1.md) | Diagnosticar | 75 min |
| | [Lab 2 · Una hora d'oficina](labs/lab2.md) | Trobar l'equip compromès | 2 h |

Unes **8 hores**. Curs curt, de 4 hores: L1, L2, L3 i lab 1.

## Què necessites

```bash
sudo apt install wireshark tshark          # digues que NO cal que capturi qualsevol usuari, de moment
git clone https://github.com/diegogonzalez48/Transit-Segur && cd Transit-Segur
```

Les captures són **inventades** i ja són al repositori (`exemples/captures`). No has d'escoltar cap xarxa per fer el curs.

!!! warning "Versió de Wireshark"
    El 16 de desembre de 2026 es van arreglar 17 fallades de seguretat, algunes en obrir captures: fes servir la **5.0.1**, la **4.6.11** o una de posterior. La d'Ubuntu rep els pegats pel seu costat i pot portar un altre número: `sudo apt update && sudo apt upgrade`. Un fitxer `.pcap` d'un desconegut és un fitxer perillós: obre'l en una màquina virtual.

!!! danger "🔒 Ubuntu 26.04: «You don't have permission to read the file»"
    El fitxer és teu, els permisos són bons i `tshark` no el pot llegir. No ets tu: el seu perfil d'**AppArmor** només li deixa obrir fitxers a `/tmp`. Ho vam descobrir fent les proves d'aquest curs.

    **No desactivis AppArmor.** Afegeix una regla que només permeti captures teves dins de la teva carpeta:

    ```bash
    echo 'owner file rw @{HOME}/**.pcap{,ng}{,.gz},' | sudo tee /etc/apparmor.d/local/tshark
    sudo apparmor_parser -r /etc/apparmor.d/tshark
    ```

    O treballa a `/tmp`, que s'esborra en reiniciar. Per veure què ha bloquejat: `sudo dmesg | grep DENIED`.

!!! note "Llicència i autoria"
    Material docent de Diego González (curs 2026-27), amb llicència [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca). Wireshark és una marca de la Wireshark Foundation.
