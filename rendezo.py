#!/usr/bin/env python3
"""Automatikus fajlrendezo script v1.0"""
import os, shutil, logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')

def rendezi(cel_mappa):
    logging.info(f"Rendezes inditasa: {cel_mappa}")
    if not os.path.exists(cel_mappa):
        logging.error("Hiba: A mappa nem letezik!"); return
    szabalyok = {'.pdf':'PDF_Dokumentumok','.docx':'Word_Fajlok','.xlsx':'Excel_Tablaszatok','.jpg':'Kepek','.png':'Kepek','.zip':'Tomoritett_Fajlok','.txt':'Szoveges_Fajlok'}
    db = 0
    for fajl in os.listdir(cel_mappa):
        utvonal = os.path.join(cel_mappa, fajl)
        if os.path.isfile(utvonal):
            _, ext = os.path.splitext(fajl)
            if ext.lower() in szabalyok:
                mappa = os.path.join(cel_mappa, szabalyok[ext.lower()])
                os.makedirs(mappa, exist_ok=True)
                shutil.move(utvonal, os.path.join(mappa, fajl))
                logging.info(f"OK: {fajl} -> {szabalyok[ext.lower()]}/"); db += 1
    logging.info(f"KESZ! {db} fajl lett rendezve.")

if __name__ == "__main__":
    teszt = "./teszt"
    os.makedirs(teszt, exist_ok=True)
    open(os.path.join(teszt, "szamla.pdf"), "w").close()
    open(os.path.join(teszt, "foto.png"), "w").close()
    rendezi(teszt)
