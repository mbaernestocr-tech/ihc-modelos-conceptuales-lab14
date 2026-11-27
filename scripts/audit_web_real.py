# -*- coding: utf-8 -*-
# Fuente B (guía v6): auditoría REAL «web vitals de laboratorio + responsive + rasgos web» de 14 sitios financieros (7 PE + 7 INT).
# Solo la PORTADA, un día, un equipo, una red. LCP y CLS son de laboratorio (no CrUX). INP no se mide: requiere interacciones reales.
# Los fallos y bloqueos se REGISTRAN como NO VÁLIDA y no se promedian.
import csv, datetime, os, re, sys
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
here = os.path.dirname(os.path.abspath(__file__)); ws = os.path.dirname(here)   # raíz del repositorio
import glob
D03 = os.path.join(ws, 'datos')
EVID = os.path.join(ws, 'evidencias_auditoria'); os.makedirs(EVID, exist_ok=True)
SITIOS = [('BVL', 'PE', 'https://www.bvl.com.pe/'), ('SMV', 'PE', 'https://www.smv.gob.pe/'), ('BCRP', 'PE', 'https://www.bcrp.gob.pe/'),
          ('SBS', 'PE', 'https://www.sbs.gob.pe/'), ('BCP', 'PE', 'https://www.viabcp.com/'), ('Interbank', 'PE', 'https://interbank.pe/'),
          ('BBVA Perú', 'PE', 'https://www.bbva.pe/'), ('Yahoo Finance', 'INT', 'https://finance.yahoo.com/'), ('Investing.com', 'INT', 'https://www.investing.com/'),
          ('NYSE', 'INT', 'https://www.nyse.com/'), ('JPX', 'INT', 'https://www.jpx.co.jp/'), ('Saudi Exchange', 'INT', 'https://www.saudiexchange.sa/'),
          ('B3', 'INT', 'https://www.b3.com.br/'), ('Interactive Brokers', 'INT', 'https://www.interactivebrokers.com/')]
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
INIT = """window.__v={lcp:0,cls:0};try{new PerformanceObserver(l=>{for(const e of l.getEntries())__v.lcp=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});
new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)__v.cls+=e.value}).observe({type:'layout-shift',buffered:true})}catch(e){}"""
JS = r"""()=>{const q=s=>[...document.querySelectorAll(s)], n=performance.getEntriesByType('navigation')[0]||{};
 const vis=q('a[href],button,input:not([type=hidden]),select').filter(e=>{const r=e.getBoundingClientRect();return r.width>1&&r.height>1});
 return {titulo:document.title.slice(0,90), lang:document.documentElement.lang||'', viewport_meta:(document.querySelector('meta[name=viewport]')||{}).content||'',
 manifest:q('link[rel=manifest]').length?1:0, landmark_nav:q('nav,[role=navigation]').length, h1:q('h1').length, botones_enlaces_visibles:vis.length,
 objetivos_menor24:vis.filter(e=>{const r=e.getBoundingClientRect();return r.width<24||r.height<24}).length,
 enlaces_sin_href_real:q('a[href="#"],a[href^="javascript:"],a:not([href])').length, texto_len:(document.body.innerText||'').length,
 lcp_ms:Math.round(__v.lcp), cls:+__v.cls.toFixed(3), load_ms:Math.round(n.loadEventEnd||0)}}"""

def medir(br, nombre, region, url):
    fila = {'sitio': nombre, 'region': region, 'url': url, 'fecha_hora_local': datetime.datetime.now().isoformat(timespec='seconds'), 'estado': 'NO VÁLIDA', 'motivo': ''}
    for intento in (1, 2):
        ctx = br.new_context(viewport={'width': 1366, 'height': 768}, user_agent=UA, locale='es-PE')
        try:
            pg = ctx.new_page(); pg.add_init_script(INIT); peso = {'b': 0, 'n': 0}
            cdp = ctx.new_cdp_session(pg); cdp.send('Network.enable')
            cdp.on('Network.loadingFinished', lambda e: (peso.__setitem__('b', peso['b'] + e.get('encodedDataLength', 0)), peso.__setitem__('n', peso['n'] + 1)))
            r = pg.goto(url, wait_until='domcontentloaded', timeout=45000)
            try: pg.wait_for_load_state('load', timeout=30000)
            except Exception: pass
            pg.wait_for_timeout(6000)
            m = pg.evaluate(JS); status = r.status if r else 0
            if status >= 400 or m['texto_len'] < 300 or re.search(r'access denied|captcha|just a moment|forbidden|acceso denegado', m['titulo'], re.I):
                fila['motivo'] = f'HTTP {status}, texto {m["texto_len"]}, título «{m["titulo"][:40]}»'; continue
            fila.update(m); fila.update(estado='OK', motivo='', http=status, peso_kb=round(peso['b'] / 1024), peticiones=peso['n'],
                                        sw_registrado=pg.evaluate("async()=>navigator.serviceWorker?(await navigator.serviceWorker.getRegistrations()).length:0"))
            slug = re.sub(r'\W+', '_', nombre)
            pg.screenshot(path=os.path.join(EVID, f'{slug}_1366.png'))
            for w, h in ((768, 1024), (360, 740)):
                pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(1500)
                fila[f'desborde_px_{w}'] = pg.evaluate('Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)')
            pg.screenshot(path=os.path.join(EVID, f'{slug}_360.png'))
            fila['desborde_px_1366'] = 0
            pg.set_viewport_size({'width': 1366, 'height': 768}); pg.wait_for_timeout(500)
            fila['desborde_px_1366'] = pg.evaluate('Math.max(0,document.documentElement.scrollWidth-document.documentElement.clientWidth)')
            return fila
        except Exception as ex:
            fila['motivo'] = str(ex).split('\n')[0][:140]
        finally:
            ctx.close()
    return fila

with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome', headless=True)
    filas = []
    for s in SITIOS:
        f = medir(br, *s); filas.append(f)
        print(f['sitio'], f['estado'], f.get('lcp_ms', ''), f.get('cls', ''), f.get('peso_kb', ''), f.get('desborde_px_360', ''), f['motivo'], flush=True)
    br.close()
cols = ['sitio', 'region', 'url', 'fecha_hora_local', 'estado', 'motivo', 'http', 'titulo', 'lang', 'viewport_meta', 'lcp_ms', 'cls', 'load_ms', 'peso_kb', 'peticiones',
        'desborde_px_360', 'desborde_px_768', 'desborde_px_1366', 'botones_enlaces_visibles', 'objetivos_menor24', 'enlaces_sin_href_real', 'landmark_nav', 'h1', 'manifest', 'sw_registrado', 'texto_len']
with open(os.path.join(D03, '26.11.27.W14.T14_auditoria_web_vitals_responsive_sitios_reales.csv'), 'w', newline='', encoding='utf-8-sig') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, extrasaction='ignore'); w.writeheader(); w.writerows(filas)
print('VÁLIDOS', sum(f['estado'] == 'OK' for f in filas), 'de', len(filas))
