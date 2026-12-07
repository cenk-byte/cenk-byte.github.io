import re, sys, html
def satir(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w/])_(.+?)_(?![\w/])', r'<em>\1</em>', t)
    t = re.sub(r'(https?://[^\s<]+[^\s<.,;:)])', r'<a href="\1">\1</a>', t)
    t = re.sub(r'(?<![\w/">])([\w.+-]+@[\w-]+\.[\w.-]+\w)', r'<a href="mailto:\1">\1</a>', t)
    return t
def cevir(md):
    out, liste = [], None
    def kapat():
        nonlocal liste
        if liste: out.append('</%s>' % liste); liste = None
    for l in md.splitlines():
        if not l.strip(): kapat(); continue
        m = re.match(r'(#+) (.*)', l)
        if m: kapat(); n = len(m.group(1)); out.append('<h%d>%s</h%d>' % (n, satir(m.group(2)), n)); continue
        if l.strip() == '---': kapat(); out.append('<hr>'); continue
        m = re.match(r'(- |\d+\. )(.*)', l)
        if m:
            tur = 'ul' if m.group(1) == '- ' else 'ol'
            if liste != tur: kapat(); out.append('<%s>' % tur); liste = tur
            out.append('<li>%s</li>' % satir(m.group(2))); continue
        kapat(); out.append('<p>%s</p>' % satir(l))
    kapat(); return '\n'.join(out)
def sayfa(kaynak, hedef, baslik):
    govde = cevir(open(kaynak, encoding='utf-8').read())
    open(hedef, 'w', encoding='utf-8').write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s</title>
<style>body{font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;line-height:1.6;color:#1c1f24;background:#f6f7f9;margin:0}
main{max-width:760px;margin:0 auto;padding:32px 20px 64px;background:#fff}h1{font-size:1.7rem;margin-top:1.2em}h2{font-size:1.15rem;margin-top:1.6em}
a{color:#b85a00}hr{margin:48px 0;border:0;border-top:2px solid #e3e6ea}nav{font-size:.9rem;margin-bottom:8px}</style></head>
<body><main><nav><a href="./">Bang Shot</a> · <a href="privacy.html">Privacy / Gizlilik</a> · <a href="delete-account.html">Delete account / Hesap silme</a></nav>
%s
</main></body></html>
''' % (baslik, govde))
K = sys.argv[1]
sayfa(K + '/gizlilik_politikasi.md', 'bangshot/privacy.html', 'Bang Shot — Privacy Policy')
sayfa(K + '/hesap_silme.md', 'bangshot/delete-account.html', 'Bang Shot — Delete your account')
