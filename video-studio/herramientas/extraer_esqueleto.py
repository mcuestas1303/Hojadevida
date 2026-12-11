"""Saca el esqueleto (33 puntos por fotograma) de un cuerpo que se mueve en un video, en la PC y gratis.
Uso: python herramientas/extraer_esqueleto.py <video> <modelo .task> <salida.json>
Modelo: ~/.cache/mediapipe/pose_landmarker_heavy.task (se baja una vez; ver SETUP_ENTORNO.md). Probado el 2026-12-11:
en una persona sale limpio; en un animal parado en dos patas sale pero impreciso. La referencia nunca entra al repositorio."""
import sys, json, cv2, mediapipe as mp
from mediapipe.tasks import python as P
from mediapipe.tasks.python import vision as V
vid, modelo, out = sys.argv[1:4]
o = V.PoseLandmarkerOptions(base_options=P.BaseOptions(model_asset_path=modelo), running_mode=V.RunningMode.VIDEO, num_poses=1, min_pose_detection_confidence=0.3, min_pose_presence_confidence=0.3, min_tracking_confidence=0.3)
cap = cv2.VideoCapture(vid); fps = cap.get(cv2.CAP_PROP_FPS); R = []; i = 0
with V.PoseLandmarker.create_from_options(o) as L:
    while True:
        ok, fr = cap.read()
        if not ok: break
        r = L.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)), int(i * 1000 / fps))
        R.append([[round(p.x, 4), round(p.y, 4), round(p.visibility, 2)] for p in r.pose_landmarks[0]] if r.pose_landmarks else None); i += 1
json.dump({'fps': fps, 'w': int(cap.get(3)), 'h': int(cap.get(4)), 'cuadros': R}, open(out, 'w'))
print('cuadros', len(R), 'con esqueleto', sum(1 for x in R if x), 'fps', fps)
