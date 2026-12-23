# -*- coding: utf-8 -*-
# 10 servizi ad alto valore. Uso: python genera_top10.py  (testi + immagini, idempotente)
import io, os, subprocess, sys
from PIL import Image
BASE = os.path.dirname(os.path.abspath(__file__)); GA = r"C:\Users\mirco\Desktop\gemini_auto"
TMP = os.path.join(GA, 'test_out', 'servizi_top10'); UP = os.path.join(BASE, 'wp-content', 'uploads', '2026', '12')
EDI = 'servizi-agli-edifici/edilizia'; SIC = 'servizi-alle-aziende/sicurezza'; SAL = 'servizi-ai-cittadini/salute'
# cartella, slug, titolo, cosa, include, da indicare, soggetto immagine
L = [
 (EDI,'impianto-fotovoltaico-con-accumulo','Impianto fotovoltaico con accumulo',"installare un impianto fotovoltaico con batteria","sopralluogo, dimensionamento, installazione di pannelli e accumulo e pratiche di allaccio","consumi annui in bolletta, tipo di tetto, orientamento e foto","technicians installing solar panels on a tiled roof in Italy"),
 (EDI,'colonnine-di-ricarica','Colonnine di ricarica per auto elettriche',"installare una colonnina di ricarica a casa, in condominio o in azienda","verifica dell'impianto, scelta del punto di ricarica, installazione e certificazione","potenza del contatore, posizione del posto auto e modello del veicolo","electric car charging at a wall box in an Italian home garage"),
 (EDI,'sostituzione-caldaia','Sostituzione caldaia',"sostituire la caldaia","sopralluogo, scelta del generatore, rimozione del vecchio apparecchio, installazione e collaudo","modello attuale, metri quadri, numero di bagni e tipo di scarico fumi","heating technician installing a new wall-mounted boiler"),
 (EDI,'trasformazione-vasca-in-doccia','Trasformazione vasca in doccia',"sostituire la vasca con una doccia","rimozione della vasca, piatto doccia, box, rubinetteria e finiture","misure della vasca, foto del bagno e posizione degli scarichi","modern walk-in shower with glass panel in a renovated Italian bathroom"),
 (EDI,'montascale','Montascale per anziani e disabili',"installare un montascale","sopralluogo, progetto su misura, installazione, collaudo e assistenza","forma e larghezza della scala, numero di piani e foto","elderly woman comfortably using a stairlift in an Italian house"),
 (EDI,'pergole-e-tende-da-sole','Pergole e tende da sole',"montare una pergola o una tenda da sole","rilievo delle misure, scelta di struttura e tessuto, montaggio ed eventuale motorizzazione","misure dello spazio, esposizione, foto e vincoli del condominio","bioclimatic pergola on a sunny terrace in Rome"),
 (EDI,'addolcitori-e-depuratori-acqua','Addolcitori e depuratori d\'acqua',"installare un addolcitore o un depuratore d'acqua","analisi delle esigenze, scelta dell'impianto, installazione e manutenzione","numero di persone, problema riscontrato e spazio disponibile","water softener system installed neatly in a utility room"),
 (SIC,'videosorveglianza-casa-e-azienda','Videosorveglianza per casa e azienda',"installare un sistema di videosorveglianza","sopralluogo, scelta delle telecamere, installazione, configurazione e assistenza","aree da controllare, metratura e connessione disponibile","security camera mounted on the facade of an Italian house at dusk"),
 (SIC,'porte-blindate-e-serrature','Porte blindate e serrature di sicurezza',"montare una porta blindata o cambiare serratura","rilievo, scelta della classe di sicurezza, montaggio e finiture","misure del vano, tipo di porta attuale e foto","installer fitting a security door in an Italian apartment building"),
 (SAL,'badanti-e-assistenza-anziani','Badanti e assistenza anziani',"trovare una badante o assistenza per un familiare anziano","valutazione delle necessita, ricerca del profilo, orari diurni o convivenza e sostituzioni","ore richieste, autonomia della persona, zona e data di inizio","caregiver smiling and chatting with an elderly man at home"),
]
os.makedirs(TMP, exist_ok=True); os.makedirs(UP, exist_ok=True)
for i, (d, s, t, cosa, inc, prep, sogg) in enumerate(L):
    out = os.path.join(BASE, '_lazio', *d.split('/')); os.makedirs(out, exist_ok=True)
    p = os.path.join(out, s + '-roma-e-lazio.html')
    if not os.path.exists(p):
        desc = 'Vuoi %s a Roma e nel Lazio? Richiedi preventivi gratuiti e senza impegno.' % cosa
        cats = '["servizi/%s", "servizi/%s"]' % (d, d.split('/')[0])
        head = ['---','layout: "avada-articolo"','title: "%s a Roma e nel Lazio"' % t,'description: "%s"' % desc,'seo_title: "%s - Servizi Lazio"' % t,
                'date: "2026-12-23T09:00:00"','last_modified_at: "2026-12-23T09:00:00"','wp_id: %d' % (94001+i),'wp_tipo: "post"','categorie: '+cats,
                'excerpt: "%s"' % desc,'render_with_liquid: false','categorie_visibili: '+cats,'---']
        body = ['<h2>%s</h2>' % t, '<p>Se vuoi %s, confronta le proposte di operatori attivi a Roma e nelle province del Lazio prima di decidere.</p>' % cosa,
                '<h2>Cosa può comprendere il servizio</h2>', '<p>%s. Voci incluse, tempi e costi vanno indicati nel preventivo.</p>' % (inc[0].upper()+inc[1:]),
                '<h2>Cosa indicare nella richiesta</h2>', '<p>Per una proposta precisa specifica %s.</p>' % prep,
                '<h2>Come ottenere un preventivo</h2>', '<p>Compila il <strong>form</strong> qui in fondo: la richiesta è <strong>gratuita e senza impegno</strong>.</p>']
        io.open(p,'w',encoding='utf-8',newline='\n').write('\n'.join(head+body).replace('necessita,','necessità,')+'\n')
    x = io.open(p, encoding='utf-8').read()
    if 'thumb_full:' in x: continue
    w_ = os.path.join(TMP, s + '.webp')
    if not os.path.exists(w_):
        subprocess.run([sys.executable, os.path.join(GA,'img.py'), sogg, '--profilo','blog','--nome',s,'--out',TMP,'--tentativi','2'], capture_output=True, text=True, cwd=GA, timeout=900)
    if not os.path.exists(w_): print('STOP non generata', s); break
    im = Image.open(w_).convert('RGB'); w, h = im.size; hh = round(1200*h/w); m = min(w, h)
    im.resize((1200,hh)).save(os.path.join(UP,s+'.jpg'), quality=82)
    im.resize((320,202)).save(os.path.join(UP,s+'-320x202.jpg'), quality=82)
    im.crop(((w-m)//2,(h-m)//2,(w+m)//2,(h+m)//2)).resize((66,66)).save(os.path.join(UP,s+'-66x66.jpg'), quality=80)
    u = '/wp-content/uploads/2026/12/' + s
    add = ('og_image: "https://servizi.lazio.it%s.jpg"\nog_w: "1200"\nog_h: "%d"\nog_type: "image/jpeg"\nthumb: "%s-66x66.jpg"\nthumb_full: "%s.jpg"\n'
           'thumb_alt: "%s"\nthumb_card: "%s-320x202.jpg"\nthumb_w: "1200"\nthumb_h: "%d"\nthumb_caption: ""\n') % (u,hh,u,u,t.replace('"',''),u,hh)
    io.open(p,'w',encoding='utf-8',newline='\n').write(x.replace('wp_tipo: "post"\n','wp_tipo: "post"\n'+add,1)); print('OK', s, flush=True)
print('FINE')
