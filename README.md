# Trànsit segur

**🌐 Web: <https://diegogonzalez48.github.io/Transit-Segur/>**

Llegir la xarxa amb Wireshark i `tshark`: què és normal, què falla i què fa un equip compromès. CFGS ASIX, perfil professional en ciberseguretat (suport per a 0370, 0375, 0378, C037 i C038). Unes 8 hores.

| Carpeta | Què hi ha |
| --- | --- |
| `exemples/captures` | Vuit captures inventades i el guió que les fa |
| `exemples/lab2` | Genera una captura diferent per a cada grup i en corregeix les respostes |
| `exemples/trames.py` | Peces per fer-ne de pròpies amb Scapy. Només escriu fitxers: no envia res |

## Proves

```bash
sudo apt install tshark python3-scapy
python3 proves/prova.py
```

A GitHub, amb Ubuntu 26.04, quan canvien els guions i l'1 de cada mes.

**No provat:** captures d'una xarxa real, els menús de Wireshark (el nom exacte pot variar segons la versió i l'idioma) i els laboratoris amb alumnat.

El web es genera amb [Zensical](https://zensical.org/) i es publica a GitHub Pages amb cada `push` a `main` (Settings → Pages → Source: GitHub Actions).

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

Contingut: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ca).
