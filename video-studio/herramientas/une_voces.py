"""Une las líneas de voz sueltas de un proyecto (05_audio/voz_NN_quien.wav y duraciones.json) en un archivo por voz, con 0,5 s de silencio
entre líneas, y escribe 05_audio/tramos.json con el tramo de cada línea para LINEAS de codigo/video.py. Uso: python herramientas/une_voces.py <carpeta del proyecto>"""
import json, sys, wave
from pathlib import Path
import numpy as np
A = Path(sys.argv[1]) / "05_audio"
d = json.loads((A / "duraciones.json").read_text(encoding="utf-8"))
out = {"tin": [], "tan": []}; pos = {"tin": 0.0, "tan": 0.0}; tr = {}; sr = None
for x in d:
    w = wave.open(str(A / f"voz_{x['n']:02d}_{x['quien']}.wav")); sr = w.getframerate(); assert w.getnchannels() == 1 and w.getsampwidth() == 2
    y = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2"); q = x["quien"]
    sil = np.zeros(int(0.5 * sr), dtype="<i2"); out[q] += [sil, y]; pos[q] += 0.5
    tr[x["n"]] = (round(pos[q], 3), round(pos[q] + len(y) / sr, 3)); pos[q] += len(y) / sr
for q in out:
    y = np.concatenate(out[q] + [np.zeros(int(0.5 * sr), dtype="<i2")])
    w = wave.open(str(A / f"voz_{q}.wav"), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes()); w.close()
(A / "tramos.json").write_text(json.dumps(tr, indent=1) + "\n", encoding="utf-8"); print(sr, tr)
