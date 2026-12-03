# Турецкий 46b, второй проход (03.12.2026): переписаны плохо понятые реплики прохода _p1 (понято 89,4 %, за окно 124).
import json, os
P = os.path.join(os.path.dirname(__file__), '..', '46b.json')
FIX = {
 0: "Ay! Bakın, bakın!",
 17: "Ay! Hiç buhar yok! Sobam söndü mü?",
 22: "Durun. Önce nefesimize bakalım.",
 39: "Görünmeyen su mu? Büyü gibi!",
 50: "Bir bulut! Gökteki gibi!",
 54: "Damlalar mı? Görünüyor mu?",
 57: "Evet! Bulutlar da minik damlalardan. Sis de öyle.",
 74: "Yani hiç donmuyor mu?",
 81: "Az kaldı Filya! Donmaz, sadece soğur.",
 84: "Biliyordum! Ben sıcak bir ejderhayım!",
 108: "Oh! Patilerim ısındı! Nefes ısıtıyor!",
 124: "Ah, rüzgar yüzümde!",
 125: "Bulutum peşimden geliyor!",
 143: "Görünmez! Evin içi sıcak.",
 151: "Hayır! Kardan adam nefes almaz!",
 159: "Görünmez! Yazın hava sıcak!",
 161: "Evet, görünüyor! Çok güzel kokuyor!",
 188: "Hepsi su ama çok farklı!",
}
d = json.load(open(P))
for k, v in FIX.items(): assert str(k) in d['tr']; d['tr'][str(k)] = v
d['de_79'] = {"79": "Im Sommer und drinnen ist es warm. Der Dampf bleibt unsichtbar."}
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('tr: переписано', len(FIX))
