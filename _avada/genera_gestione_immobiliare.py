# -*- coding: utf-8 -*-
# 10 annunci "gestione immobiliare" in Servizi immobiliari. Uso: python genera_gestione_immobiliare.py testi|immagini [N]. Idempotente.
import io, os, re, subprocess, sys
BASE = os.path.dirname(os.path.abspath(__file__))
CAT = 'servizi/servizi-ai-cittadini/servizi-immobiliari'
OUT = os.path.join(BASE, '_lazio', 'servizi-ai-cittadini', 'servizi-immobiliari')
GA = r"C:\Users\mirco\Desktop\gemini_auto"
TMP = os.path.join(GA, 'test_out', 'servizi_immobiliari')
UP = os.path.join(BASE, 'wp-content', 'uploads', '2026', '12')
DATE = '2026-12-23T08:00:00'
# slug, titolo, cosa, include, da preparare, soggetto immagine
L = [
 ('gestione-immobili-in-affitto', 'Gestione immobili in affitto', 'gestire un immobile in affitto', 'ricerca degli inquilini, controllo dei pagamenti, rapporti con l\'inquilino e coordinamento delle riparazioni', 'indirizzo, metratura, stato dell\'immobile e contratto in corso se presente', 'property manager handing apartment keys to a tenant in a bright Italian flat'),
 ('gestione-affitti-brevi', 'Gestione affitti brevi e case vacanze', 'gestire affitti brevi e case vacanze', 'pubblicazione sui portali, check-in e check-out, pulizie, cambio biancheria e adempimenti per gli ospiti', 'zona, posti letto, foto dell\'alloggio e calendario di disponibilità', 'elegant holiday apartment in Rome ready for guests, folded towels on the bed'),
 ('property-management', 'Property management per proprietari', 'affidare il tuo patrimonio immobiliare a un property manager', 'un referente unico per canoni, scadenze, manutenzioni e rendiconti periodici', 'numero di immobili, destinazione d\'uso e servizi che vuoi delegare', 'property manager reviewing documents and building plans at a desk, Rome view from window'),
 ('gestione-contratti-di-locazione', 'Gestione contratti di locazione', 'gestire i contratti di locazione', 'preparazione del contratto, registrazione, rinnovi, disdette e aggiornamento del canone', 'dati catastali, dati delle parti, canone concordato e durata desiderata', 'hands signing a rental contract on a wooden table with house keys'),
 ('manutenzione-immobili', 'Manutenzione di immobili in gestione', 'organizzare la manutenzione dei tuoi immobili', 'interventi ordinari e urgenti, sopralluoghi periodici e coordinamento di idraulici, elettricisti e muratori', 'tipo di problema, foto, urgenza e disponibilità per il sopralluogo', 'handyman repairing a radiator in an Italian apartment'),
 ('gestione-locali-commerciali', 'Gestione locali commerciali e uffici', 'gestire negozi, uffici e capannoni', 'ricerca del conduttore, contratti commerciali, spese e controllo dello stato dei locali', 'superficie, categoria catastale, impianti e attività consentite', 'empty modern commercial space with large shop windows on an Italian street'),
 ('gestione-seconde-case', 'Gestione e custodia seconde case', 'custodire una seconda casa al mare, in campagna o in città', 'visite di controllo, arieggiamento, piccole manutenzioni e gestione delle chiavi', 'località, frequenza delle visite e impianti da controllare', 'holiday house near the Lazio coast with shutters and a small garden'),
 ('home-staging', 'Home staging per vendere o affittare casa', 'preparare casa alla vendita o all\'affitto', 'consulenza sugli spazi, allestimento degli ambienti e servizio fotografico', 'planimetria, foto attuali, arredi disponibili e tempi', 'staged bright living room with neutral furniture, real estate photography'),
 ('ricerca-e-selezione-inquilini', 'Ricerca e selezione inquilini', 'trovare un inquilino affidabile', 'annuncio, visite, raccolta dei documenti e verifica delle garanzie', 'canone richiesto, data di disponibilità e requisiti desiderati', 'real estate agent showing an apartment to a young couple'),
 ('rendiconto-e-pratiche-immobili', 'Rendiconto e pratiche per proprietari', 'tenere in ordine spese, incassi e pratiche dei tuoi immobili', 'registro di incassi e uscite, scadenze, archivio documenti e supporto ai rapporti con il condominio', 'elenco degli immobili, spese ricorrenti e documenti già disponibili', 'accountant organizing property folders with a small house model on the desk'),
 ('gestione-affitti-transitori', 'Gestione affitti transitori', 'affittare casa con contratti transitori', 'valutazione dei requisiti, preparazione del contratto, raccolta dei documenti e gestione di ingressi e uscite', 'zona, arredi presenti, periodo di disponibilità e canone desiderato', 'young professional with a suitcase entering a furnished apartment in Rome'),
 ('affitto-stanze-a-studenti', 'Gestione affitto stanze a studenti', 'affittare stanze a studenti universitari', 'annuncio delle stanze, selezione, contratti per studenti, incassi e gestione degli spazi comuni', 'numero di stanze, vicinanza agli atenei, foto e spese incluse', 'tidy student room with a desk and books in a shared Italian apartment'),
 ('pulizie-e-check-in-case-vacanze', 'Check-in e pulizie per case vacanze', 'delegare check-in e pulizie della tua casa vacanze', 'accoglienza degli ospiti, pulizie tra un soggiorno e l\'altro, lavanderia e controllo delle dotazioni', 'indirizzo, metratura, numero di letti e frequenza degli arrivi', 'cleaner making the bed with fresh linen in a holiday apartment'),
 ('pratiche-cin-affitti-brevi', 'Pratiche per affitti brevi e CIN', 'mettere in regola un alloggio per gli affitti brevi', 'supporto per il codice identificativo, le comunicazioni richieste e la verifica delle dotazioni di sicurezza', 'dati catastali, indirizzo, tipo di alloggio e documenti già presentati', 'consultant helping a homeowner with paperwork at a kitchen table'),
 ('ristrutturazione-per-mettere-a-reddito', 'Ristrutturare casa per metterla a reddito', 'rinnovare un immobile prima di affittarlo', 'sopralluogo, proposta di interventi, coordinamento delle imprese e consegna pronta per la locazione', 'planimetria, foto, budget indicativo e tipo di affitto previsto', 'renovation in progress in an Italian apartment, architect checking plans'),
]
def path(s): return os.path.join(OUT, s + '-roma-e-lazio.html')
def testi():
    os.makedirs(OUT, exist_ok=True); n = 0
    for i, (s, t, cosa, inc, prep, _) in enumerate(L):
        if os.path.exists(path(s)): continue
        title = t + ' a Roma e nel Lazio'
        desc = 'Vuoi %s a Roma e nel Lazio? Richiedi preventivi gratuiti e senza impegno.' % cosa
        cats = '["%s"]' % CAT
        head = ['---', 'layout: "avada-articolo"', 'title: "%s"' % title, 'description: "%s"' % desc, 'seo_title: "%s - Servizi Lazio"' % t,
                'date: "%s"' % DATE, 'last_modified_at: "%s"' % DATE, 'wp_id: %d' % (93001 + i), 'wp_tipo: "post"', 'categorie: ' + cats,
                'excerpt: "%s"' % desc, 'render_with_liquid: false', 'categorie_visibili: ' + cats, '---']
        body = ['<h2>%s</h2>' % t, '<p>Se vuoi %s senza occuparti di ogni dettaglio, puoi confrontare le proposte di operatori attivi a Roma e nelle province del Lazio.</p>' % cosa,
                '<h2>Cosa può comprendere il servizio</h2>', '<p>%s. Le attività incluse e i costi vanno indicati nel preventivo.</p>' % (inc[0].upper() + inc[1:]),
                '<h2>Cosa preparare</h2>', '<p>Per una proposta precisa indica %s.</p>' % prep,
                '<h2>Come ottenere un preventivo</h2>', '<p>Compila il <strong>form</strong> qui in fondo: la richiesta è <strong>gratuita e senza impegno</strong>.</p>']
        io.open(path(s), 'w', encoding='utf-8', newline='\n').write('\n'.join(head + body) + '\n'); n += 1
    print(n, 'annunci creati')
def immagini(mx):
    from PIL import Image
    os.makedirs(TMP, exist_ok=True); os.makedirs(UP, exist_ok=True); done = 0
    for s, t, _, _, _, sogg in L:
        t0 = io.open(path(s), encoding='utf-8').read()
        if 'thumb_full:' in t0: continue
        if done >= mx: break
        webp = os.path.join(TMP, s + '.webp')
        if not os.path.exists(webp):
            subprocess.run([sys.executable, os.path.join(GA, 'img.py'), sogg, '--profilo', 'blog', '--nome', s, '--out', TMP, '--tentativi', '2'], capture_output=True, text=True, cwd=GA, timeout=900)
        if not os.path.exists(webp): print('STOP: non generata', s); break
        im = Image.open(webp).convert('RGB'); w, h = im.size; hh = round(1200 * h / w)
        im.resize((1200, hh)).save(os.path.join(UP, s + '.jpg'), quality=82)
        im.resize((320, 202)).save(os.path.join(UP, s + '-320x202.jpg'), quality=82)
        m = min(w, h); im.crop(((w - m) // 2, (h - m) // 2, (w + m) // 2, (h + m) // 2)).resize((66, 66)).save(os.path.join(UP, s + '-66x66.jpg'), quality=80)
        u = '/wp-content/uploads/2026/12/' + s
        add = ('og_image: "https://servizi.lazio.it%s.jpg"\nog_w: "1200"\nog_h: "%d"\nog_type: "image/jpeg"\nthumb: "%s-66x66.jpg"\nthumb_full: "%s.jpg"\n'
               'thumb_alt: "%s"\nthumb_card: "%s-320x202.jpg"\nthumb_w: "1200"\nthumb_h: "%d"\nthumb_caption: ""\n') % (u, hh, u, u, t, u, hh)
        io.open(path(s), 'w', encoding='utf-8', newline='\n').write(t0.replace('wp_tipo: "post"\n', 'wp_tipo: "post"\n' + add, 1)); done += 1
        print('OK', s, flush=True)
    print('FINE', done)
if sys.argv[1] == 'testi': testi()
else: immagini(int(sys.argv[2]) if len(sys.argv) > 2 else 99)
