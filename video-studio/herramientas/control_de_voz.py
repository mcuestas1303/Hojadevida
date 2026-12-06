#!/usr/bin/env python3
"""Control de voz ANTES de mezclar y de renderizar: cada línea de voz contra su texto, con `revisar_voz.py` (Whisper local, gratis).

    python herramientas/control_de_voz.py <proyecto>

Nació el 2026-12-06 (piloto del universo): «Oort» sonaba «Oot» en la línea 11 y se supo recién en la firma de sonido, con el
video ya renderizado, compuesto y firmado por tres oficios. El paso A9 del método («voz contra guion») estaba escrito y nadie
lo corría. Ahora lo corre `control_previo.py`.

Lee `05_audio/linea_de_tiempo.json` (texto de cada línea) y `05_audio/voz_NN_<quien>.wav`. Una línea que el reconocedor oye
distinta es NO PASA, salvo que esté en `05_audio/voz_escuchada.json`:
    {"11": {"se_oye": "oot", "escucho": "dueño", "fecha": "2026-12-06", "nota": "suena bien al oído"}}
Solo una persona que la escuchó entra ahí (un agente no oye), y vale solo mientras el reconocedor siga oyendo lo mismo.
Límite: reconoce palabras; no juzga acento, entonación ni mezcla."""
import json, pathlib, re, subprocess, sys

IGUALES = {'neighbour': 'neighbor', 'neighbours': 'neighbors', 'kilometres': 'kilometers', 'centre': 'center'}


def main():
    aqui = pathlib.Path(__file__).resolve().parent; pdir = aqui.parent / 'proyectos' / sys.argv[1]; au = pdir / '05_audio'
    tl = json.loads((au / 'linea_de_tiempo.json').read_text(encoding='utf-8'))
    ok_h = json.loads((au / 'voz_escuchada.json').read_text(encoding='utf-8')) if (au / 'voz_escuchada.json').exists() else {}
    malas, faltan, n = [], [], 0
    for l in tl['lineas']:
        wav = au / f"voz_{int(l['id']):02d}_{l['quien'].lower()}.wav"
        if not wav.exists(): faltan.append(l['id']); continue
        n += 1
        r = subprocess.run([sys.executable, str(aqui / 'revisar_voz.py'), str(wav), '--guion', l['texto']], capture_output=True, text=True, encoding='utf-8', errors='replace')
        difs = []
        for d in re.findall(r'^- (.+)$', r.stdout, flags=re.M):
            m = re.match(r'CAMBIA: guion «(.+?)» → se oye «(.+?)»', d)
            if m and (IGUALES.get(m.group(2), m.group(2)) == m.group(1) or IGUALES.get(m.group(1), m.group(1)) == m.group(2)): continue
            difs.append(d)
        if not difs: continue
        h = ok_h.get(str(l['id']))
        if h and h.get('escucho') and all(h.get('se_oye', '\0') in d for d in difs): continue          # una persona la escuchó y el reconocedor sigue oyendo lo mismo
        malas.append(f"línea {l['id']} ({l['quien']}, f{l['f0']}): " + '; '.join(difs))
    pasa = not malas and not faltan
    print(('PASA' if pasa else 'NO PASA') + f' · voz contra guion: {n} líneas' + ('' if pasa else ' · ' + ' | '.join(malas + ([f"faltan los archivos de las líneas {', '.join(faltan)}"] if faltan else []))))
    sys.exit(0 if pasa else 1)


if __name__ == '__main__':
    main()
