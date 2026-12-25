from reportlab.graphics.barcode.qr import QrCodeWidget
def qr_svg(data, level='M', border=0, color='#26292E'):
    w = QrCodeWidget(data, barLevel=level)
    w.qr.make()
    m = w.qr.modules
    n = len(m)
    parts = []
    for r,row in enumerate(m):
        c=0
        while c<n:
            if row[c]:
                s=c
                while c<n and row[c]: c+=1
                parts.append(f'M{s+border} {r+border}h{c-s}v1h-{c-s}z')
            else: c+=1
    size=n+2*border
    return n, f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" shape-rendering="crispEdges"><path fill="{color}" d="{"".join(parts)}"/></svg>'
if __name__=='__main__':
    n,s=qr_svg('https://reviews.yandex.ru/shop/nashdekor.ru?utm_source=message&utm_medium=mc&utm_campaign=default')
    print(n, len(s))
