# 30.11.2026: обложки k30 на 7 языках в облаке Claude (пути — клоны веток в /home/claude/w: studio, golos-en, mebel-3d как m3). Обычный путь в облаке GitHub — cover-request.txt.
# Обложки «крупно и ярко» на 7 языках локально: python3 run_lang.py <N или sb> <папка элементов> <выходная папка>
import os, sys, subprocess, shutil
N, EL, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W = '/home/claude/w/cl/w'
os.makedirs(W, exist_ok=True); os.makedirs(OUT, exist_ok=True)
for f in ('afisha.py',): shutil.copy(f'/home/claude/w/studio/{f}', W)
shutil.copy('/home/claude/w/m3/tools/multik/oblozhka-kadr/compose.py' if os.path.exists('/home/claude/w/m3/tools/multik/oblozhka-kadr/compose.py') else '/home/claude/w/studio/compose.py', W)
shutil.copy('/home/claude/w/golos-en/oblozhka_lang.py', W)
os.makedirs(f'{W}/covers', exist_ok=True); shutil.copy('/home/claude/w/studio/covers/stil30.py', f'{W}/covers/')
src_dir = 'sb32-36' if N == 'sb' else N
os.makedirs(f'{W}/covers/{src_dir}', exist_ok=True); shutil.copy(f'/home/claude/w/studio/covers/{src_dir}/k30.py', f'{W}/covers/{src_dir}/')
EP = dict(en='EPISODE {n}', es='EPISODIO {n}', pt='EPISÓDIO {n}', de='FOLGE {n}', hi='एपिसोड {n}', fr='ÉPISODE {n}', ar='الحلقة {n}')
Q = {
 '39': dict(en='WHY DOES A SNOWFLAKE|HAVE SIX POINTS?!', es='¿POR QUÉ EL COPO|TIENE SEIS PUNTAS?!', pt='POR QUE O FLOCO|TEM SEIS PONTAS?!', de='WARUM HAT DIE FLOCKE|SECHS ZACKEN?!', hi='स्नोफ़्लेक की छह|किरणें क्यों?!', fr='POURQUOI LE FLOCON|A SIX BRANCHES ?!', ar='لماذا للندفة|ستة أشعة؟!'),
 '36': dict(en='WHERE DID THE|SNOWMAN GO?!', es='¿DÓNDE ESTÁ EL|MUÑECO DE NIEVE?!', pt='CADÊ O BONECO|DE NEVE?!', de='WO IST DER|SCHNEEMANN?!', hi='स्नोमैन|कहाँ गया?!', fr='OÙ EST PASSÉ|LE BONHOMME DE NEIGE ?!', ar='أين ذهب|رجل الثلج؟!'),
 '35': dict(en='A SPROUT UNDER|THE SNOW?!', es='¿UN BROTE BAJO|LA NIEVE?!', pt='UM BROTO DEBAIXO|DA NEVE?!', de='EIN PFLÄNZCHEN|UNTERM SCHNEE?!', hi='बर्फ़ के नीचे|अंकुर?!', fr='UNE PLANTE SOUS|LA NEIGE ?!', ar='نبتة|تحت الثلج؟!'),
 '37': dict(en='THE PUDDLE|TURNED TO ICE?!', es='¿EL CHARCO SE|HIZO HIELO?!', pt='A POÇA|VIROU GELO?!', de='DIE PFÜTZE|WURDE ZU EIS?!', hi='पोखर बन गया|बर्फ़?!', fr='LA FLAQUE EST|DEVENUE GLACE ?!', ar='البركة|صارت جليدا؟!'),
 '38': dict(en='WHO DRAWS|ON THE WINDOW?!', es='¿QUIÉN DIBUJA EN|LA VENTANA?!', pt='QUEM DESENHA|NA JANELA?!', de='WER MALT|AM FENSTER?!', hi='खिड़की पर कौन|बनाता है?!', fr='QUI DESSINE SUR|LA FENÊTRE ?!', ar='من يرسم|على النافذة؟!'),
 '40': dict(en='THE SLED GOES|BY ITSELF?!', es='¿EL TRINEO|VA SOLO?!', pt='O TRENÓ ANDA|SOZINHO?!', de='DER SCHLITTEN|FÄHRT ALLEIN?!', hi='स्लेज अपने आप|चलती है?!', fr='LA LUGE AVANCE|TOUTE SEULE ?!', ar='المزلجة|تنزل وحدها؟!'),
 '41': dict(en='WHERE DO|STARS HIDE?!', es='¿DÓNDE SE ESCONDEN|LAS ESTRELLAS?!', pt='ONDE AS ESTRELAS|SE ESCONDEM?!', de='WO VERSTECKEN SICH|DIE STERNE?!', hi='तारे कहाँ|छिपते हैं?!', fr='OÙ SE CACHENT|LES ÉTOILES ?!', ar='أين تختبئ|النجوم؟!'),
 '42': dict(en='WHY DOES IT GET|DARK SO EARLY?!', es='¿POR QUÉ OSCURECE|TAN TEMPRANO?!', pt='POR QUE ESCURECE|TÃO CEDO?!', de='WARUM WIRD ES|SO FRÜH DUNKEL?!', hi='इतनी जल्दी अँधेरा|क्यों?!', fr='POURQUOI IL FAIT|NUIT SI TÔT ?!', ar='لماذا يأتي الظلام|مبكرا؟!'),
 '43': dict(en='A BUTTERFLY|IN WINTER?!', es='¿UNA MARIPOSA|EN INVIERNO?!', pt='UMA BORBOLETA|NO INVERNO?!', de='EIN SCHMETTERLING|IM WINTER?!', hi='सर्दी में|तितली?!', fr='UN PAPILLON|EN HIVER ?!', ar='فراشة|في الشتاء؟!'),
 '44': dict(en='WHY DOES|SNOW CREAK?!', es='¿POR QUÉ CRUJE|LA NIEVE?!', pt='POR QUE A NEVE|RANGE?!', de='WARUM KNIRSCHT|DER SCHNEE?!', hi='बर्फ़ क्यों|चरमराती है?!', fr='POURQUOI LA NEIGE|CRISSE ?!', ar='لماذا يطقطق|الثلج؟!'),
 'sb': dict(en='5 EPISODES|IN A ROW!', es='¡5 EPISODIOS|SEGUIDOS!', pt='5 EPISÓDIOS|SEGUIDOS!', de='5 FOLGEN|AM STÜCK!', hi='लगातार|5 एपिसोड!', fr='5 ÉPISODES|À LA SUITE !', ar='5 حلقات|متتالية!'),
}
SB_PILL = dict(en='28 MIN', es='28 MIN', pt='28 MIN', de='28 MIN.', hi='28 मिनट', fr='28 MIN', ar='28 دقيقة')
if os.path.islink(f'{W}/el') or os.path.exists(f'{W}/el'):
    os.unlink(f'{W}/el') if os.path.islink(f'{W}/el') else shutil.rmtree(f'{W}/el')
os.symlink(EL, f'{W}/el')
for lang, q in Q[N].items():
    dst = os.path.abspath(f'{OUT}/cover_{lang}.jpg')
    series = SB_PILL[lang] if N == 'sb' else EP[lang].format(n=N)
    r = subprocess.run([sys.executable, 'oblozhka_lang.py', f'covers/{src_dir}/k30.py', dst, series, q, lang, 'el', dst], cwd=W,
                       capture_output=True, text=True, env=dict(os.environ, AR_FONT='NotoSansArabic-Black.ttf'))
    print(lang, 'ok' if r.returncode == 0 and os.path.exists(dst) else 'ОШИБКА ' + r.stderr[-600:])
