# Турецкий 45, второй проход (03.12.2026): переписаны плохо понятые и «за окном» реплики прохода _p1 (понято 87,6 %, за окно 16, 65, 121).
# «huş» распознаётся как «hoş» — пишем «huş ağacı»; «mum» (воск) — «balmumu». Запуск: python3 perevod/src/tr45tr2.py
import json, os
P = os.path.join(os.path.dirname(__file__), '..', '45.json')
FIX = {
 0: "Bakın, bir çam ağacı! Yemyeşil!",
 3: "Huş ağacı üşüyor! Şapkamı vereyim!",
 16: "Ben mi? Hiç uyumam!",
 25: "Çok sessiz. Kimse yok.",
 41: "Ay! Batıyor! İğneler çok sivri!",
 42: "İğneler iplik gibi ince. Kaygan da. Balmumu gibi.",
 43: "Balmumu mu? Bizim mumdaki gibi mi?",
 56: "Oh, ne sıcak! Çam da çay içer mi?",
 65: "Evet! Kışın su yok, kururlar.",
 67: "Doğru! Huş ağacı kışın uyur. Suyunu saklar.",
 79: "Çok iyi buldun, Filya!",
 80: "Balmumunu deneyelim mi?",
 82: "Barsik, üstüne biraz su damlat.",
 83: "Su damlattım! Ay, damla kaydı!",
 106: "Çok! Ağır kar dalları kırardı. Bu yüzden huş ağacı yapraksız.",
 107: "Akıllı huş ağacı! Akıllı çam!",
 114: "Doğru bildin, Filya! Her iğne birkaç yıl yaşar.",
 116: "Yaşasın, ben bildim!",
 118: "Bu yüzden çam hep yeşil. Kışın da, yazın da.",
 120: "Çam karı üstünde tutar. Kışın tavşanlar altına saklanır.",
 121: "Tavşan mı? Benim gibi?",
 133: "Yaşasın! Çok hızlıyız!",
 141: "Hadi oynayalım! Ağacı bilin!",
 148: "Bu bir köknar mı?",
 153: "Hayır Ron, meşe! Köknar da çam gibi yeşil.",
 155: "Siz de bildiniz mi, çocuklar?",
 160: "Çam bir şemsiye gibi. Kar üstünden kayıp düşer.",
 177: "Bu da huş ağacı. İyi geceler! Üşüme!",
}
d = json.load(open(P))
for k, v in FIX.items(): assert str(k) in d['tr']; d['tr'][str(k)] = v
json.dump(d, open(P, 'w'), ensure_ascii=False, indent=1)
print('tr: переписано', len(FIX))
