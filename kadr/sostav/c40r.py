from p3d import *
fr, out, mode = sys.argv[1], sys.argv[2], sys.argv[3]
cv = canvas(fr)
vignette(cv, .22)
if mode == 'line': finish(cv, '.', 'СЕРИЯ 40', ['САНКИ ЕДУТ САМИ?!'], out, maxw=.80, base=86)
else: finish(cv, '.', 'СЕРИЯ 40', ['САНКИ ЕДУТ', 'САМИ?!'], out, maxw=.56, base=96)
