# -*- coding: utf-8 -*-
# Riscrive corpo e meta di un articolo. Uso: python seo_articolo.py <file.html> <corpo.txt>  (corpo: riga1 seo_title, riga2 description, poi HTML)
import io, re, sys
p, src = sys.argv[1], sys.argv[2]
righe = io.open(src, encoding='utf-8-sig').read().replace('\r', '').split('\n')
st, desc, body = righe[0].strip(), righe[1].strip(), '\n'.join(righe[2:]).strip()
t = io.open(p, encoding='utf-8').read().replace('\r', '')
fm = t[:t.index('\n---', 3) + 5]
for k, v in (('seo_title', st), ('description', desc), ('excerpt', desc), ('last_modified_at', '2026-12-23T12:00:00')):
    fm = re.sub(r'(?m)^%s: .*$' % k, lambda m: '%s: "%s"' % (k, v), fm, count=1)
io.open(p, 'w', encoding='utf-8', newline='\n').write(fm + body + '\n')
print(len(st), len(desc), len(re.sub('<[^>]+>', ' ', body).split()), 'parole')
