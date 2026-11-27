# Pruebas funcionales en Chrome real de los 3 HTML + generación de CSV BOT y capturas. PRUEBA TÉCNICA: no son personas.
import os, sys, glob, csv, io, time, random, subprocess
from playwright.sync_api import sync_playwright
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__)); WS = os.path.dirname(AQUI); P = '26.11.27.W14.T14'   # WS = raíz del repositorio
HTML = os.path.join(WS, 'html')
D03 = os.path.join(WS, 'datos', 'simulados')
CAP = os.path.join(WS, 'capturas'); os.makedirs(CAP, exist_ok=True)
PORT = 8730
OK, FAIL = [], []
def chk(nombre, cond, extra=''):
    (OK if cond else FAIL).append(nombre); print(('OK   ' if cond else 'FALLA'), nombre, extra if not cond else '')
f = lambda n: f'http://127.0.0.1:{PORT}/' + os.path.basename(glob.glob(os.path.join(HTML, f'*ejercicio_14_{n}_*.html'))[0])

srv = subprocess.Popen([sys.executable, '-m', 'http.server', str(PORT), '--bind', '127.0.0.1', '--directory', HTML], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    with sync_playwright() as p:
        br = p.chromium.launch(channel='chrome', headless=True)   # requiere Google Chrome instalado
        def nueva(w=1366, h=900):
            c = br.new_context(viewport={'width': w, 'height': h}, accept_downloads=True); pg = c.new_page(); errs = []
            pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' and 'favicon' not in m.text and '404' not in m.text else None)
            return pg, errs
        reg = lambda pg: pg.evaluate('IAI.REG.map(r=>[r.variant,r.operation,r.object,r.channel,r.success])')
        S = lambda pg: pg.evaluate('JSON.parse(JSON.stringify(IAI.S))')

        # ---- 14.1
        pg, e = nueva(); pg.goto(f(1)); pg.wait_for_timeout(500)
        t = pg.inner_text('#res')
        chk('14.1 detecta objetos sin operaciones (Orden, Portafolio)', t.count('Objeto sin operaciones') == 2)
        chk('14.1 marca la etiqueta 30 días / 30 sesiones', '30 días' in t)
        chk('14.1 PlantUML con cuerpos blancos', 'BackgroundColor #FFFFFF' in pg.input_value('#puml') and 'class Activo' in pg.input_value('#puml'))
        pg.fill('#rel', 'Activo | tiene | Fantasma'); pg.click('#val')
        chk('14.1 detecta relación a objeto inexistente', 'Relación a objeto inexistente' in pg.inner_text('#res'))
        for b, ext in (('#ej', '.json'), ('#ec', '.csv'), ('#ep', '.puml')):
            with pg.expect_download() as dl: pg.click(b)
            chk(f'14.1 exporta {ext}', dl.value.suggested_filename.endswith(ext))
        pg.reload(); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(CAP, 'cap_14_1.png'))
        chk('14.1 sin errores JS', not e, e[:3])

        # ---- 14.2 A
        pg, e = nueva(); pg.goto(f(2)); pg.wait_for_selector('.escritorio')
        pg.click('.arbol [data-t="NVDA"]'); pg.keyboard.press('s')
        chk('14.2A sin consentimiento no registra', len(reg(pg)) == 0 and 'NVDA' in S(pg)['lista'])
        pg.keyboard.press('Control+z'); pg.check('#cons')
        pg.dblclick('.arbol [data-t="NVDA"]'); chk('14.2A doble clic abre pestaña', pg.locator('.tab button[data-tab="NVDA"]').count() == 1)
        pg.keyboard.press('s'); chk('14.2A atajo S sigue', 'NVDA' in S(pg)['lista'])
        pg.keyboard.press('Control+z'); chk('14.2A Ctrl+Z deshace', 'NVDA' not in S(pg)['lista'])
        pg.click('.arbol [data-t="BVN"]', button='right'); chk('14.2A menú contextual', pg.locator('.ctx').count() == 1)
        chk('14.2A seleccionar otro activo no vacía el detalle', 'NVIDIA' in pg.inner_text('.v-detalle'))
        pg.click('.ctx [data-ctxcmd="seguir"]'); chk('14.2A seguir por clic derecho', 'BVN' in S(pg)['lista'])
        pg.drag_and_drop('.arbol [data-t="SCCO"]', '.zona'); chk('14.2A arrastrar a la lista', 'SCCO' in S(pg)['lista'])
        pg.click('[data-menu="Activo"]'); pg.click('[data-mcmd="alerta"]'); pg.fill('#fa [name=umbral]', '1'); pg.click('#fa [type=submit]')
        chk('14.2A alerta inválida muestra error', 'superar' in pg.inner_text('.modal'))
        pg.fill('#fa [name=umbral]', '99999'); pg.click('#fa [type=submit]'); chk('14.2A alerta válida', len(S(pg)['alertas']) == 1)
        pg.keyboard.press('F1'); pg.keyboard.press('Escape'); chk('14.2A Esc cierra el diálogo', pg.locator('.modal').count() == 0)
        pg.screenshot(path=os.path.join(CAP, 'cap_14_2_A.png'))
        chk('14.2A no cambia la URL', '#' not in pg.url)
        canales = {r[3] for r in reg(pg)}
        chk('14.2A registra canales distintos', {'doble_clic', 'atajo', 'clic_derecho', 'arrastrar', 'menu'} <= canales, canales)
        # ---- 14.2 B (mismo estado)
        pg.click('#bB'); pg.wait_for_selector('.web')
        chk('14.2 mismo modelo: B muestra la lista creada en A', 'Mi lista (3)' in pg.inner_text('.navweb'))
        pg.click('.tarjetas a[href="#/activo/MSFT"]'); pg.wait_for_timeout(250)
        chk('14.2B URL por activo', pg.url.endswith('#/activo/MSFT') and 'MSFT' in pg.title())
        pg.click('[data-w="seguir"]'); chk('14.2B seguir con botón', 'MSFT' in S(pg)['lista'])
        pg.click('.navweb a[href="#/lista"]'); pg.wait_for_timeout(200); pg.go_back(); pg.wait_for_timeout(300)
        chk('14.2B Atrás restaura el activo', pg.url.endswith('#/activo/MSFT') and 'Microsoft' in pg.inner_text('main'))
        chk('14.2B registra canal historial_o_url', any(r[3] == 'historial_o_url' for r in reg(pg)))
        pg.click('a[href="#/alertas/nueva?activo=MSFT"]'); pg.wait_for_selector('#fw'); pg.fill('#um', '1'); pg.click('#fw [type=submit]')
        chk('14.2B error asociado al campo', 'superar' in pg.inner_text('#ew'))
        pg.fill('#um', '99999'); pg.click('#fw [type=submit]'); pg.wait_for_timeout(300); chk('14.2B crea alerta y redirige', pg.url.endswith('#/alertas') and len(S(pg)['alertas']) == 2)
        pg.evaluate("location.hash='/activo/ZZZZ'"); pg.wait_for_timeout(200); chk('14.2B ruta inválida con recuperación', 'no encontrada' in pg.inner_text('main'))
        pg.evaluate("location.hash='/activo/NVDA'"); pg.wait_for_timeout(250); pg.screenshot(path=os.path.join(CAP, 'cap_14_2_B.png'))
        with pg.expect_download() as dl: pg.click('#exp')
        txt = open(dl.value.path(), encoding='utf-8-sig').read(); chk('14.2 exporta CSV de eventos', txt.startswith('session_id,variant,task,operation') and len(txt.splitlines()) > 10)
        pg.fill('#fm [name=action]', '=1+1'); [pg.fill(f'#fm [name={n}]', 'x') for n in ('feedback', 'expectation', 'observed_gap')]; pg.click('#fm button >> nth=0')
        with pg.expect_download() as dl: pg.click('#expm')
        chk('14.2 CSV neutraliza fórmulas', '"\'=1+1"' in open(dl.value.path(), encoding='utf-8-sig').read())
        chk('14.2 sin errores JS', not e, e[:3])
        # enlace profundo y móvil
        pg, e = nueva(375, 800); pg.goto(f(2) + '#/activo/SCCO'); pg.wait_for_selector('.web')
        chk('14.2B enlace profundo abre el activo', 'SCCO' in pg.inner_text('main h2'))
        ov = lambda: pg.evaluate('document.documentElement.scrollWidth - innerWidth')
        chk('14.2B móvil 375 sin desborde', ov() <= 1, ov()); pg.screenshot(path=os.path.join(CAP, 'cap_14_2_B_movil.png'))
        pg.click('#bA'); pg.wait_for_timeout(200); chk('14.2A móvil 375 sin desborde de página', ov() <= 1, ov())
        for n in (1, 3):
            pg.goto(f(n)); pg.wait_for_timeout(400); chk(f'14.{n} móvil 375 sin desborde', ov() <= 1, ov())

        # ---- 14.3: 8 participantes ROBOT contrabalanceados
        random.seed(2026); TR, MM = [], []
        JUEGOS = {'X': ['NVDA', 'SCCO', 'MSFT'], 'Y': ['TSLA', 'BVN', 'QQQ']}
        errores3 = []
        for n in range(1, 9):
            pg, e = nueva(); pg.goto(f(3)); pg.check('#fi [name=ok]'); pg.fill('#fi [name=n]', str(n)); pg.click('#fi button')
            for b in range(2):
                v = 'A' if 'variante A' in pg.inner_text('#panel h2') else 'B'; pg.click('#go')
                orden = [(n - 1) % 2, (n - 1) // 2 % 2]
                juego = (['X', 'Y'] if orden[1] == 0 else ['Y', 'X'])[b]; a, b2, c = JUEGOS[juego]
                for k in range(4):
                    objetivo = [a, b2, c, a][k]; ult = pg.evaluate(f"IAI.T['{objetivo}'].ultimo"); cons = pg.evaluate(f"IAI.T['{a}'].consenso")
                    if v == 'A':
                        if k in (0, 3): pg.dblclick(f'.arbol [data-t="{objetivo}"]')
                        if k == 1: pg.drag_and_drop(f'.arbol [data-t="{objetivo}"]', '.zona')
                        if k == 2: pg.click(f'.arbol [data-t="{objetivo}"]'); pg.keyboard.press('a'); pg.fill('#fa [name=umbral]', str(round(ult * 1.1, 2))); pg.click('#fa [type=submit]')
                        if k == 3: pg.click('[data-cmd="descartar"]')
                    else:
                        if k == 3: pg.go_back(); pg.wait_for_timeout(80)
                        pg.evaluate(f"location.hash='/activo/{objetivo}'") if False else None
                        pg.click('.navweb a[href="#/mercado"]'); pg.wait_for_timeout(60); pg.click(f'.tarjetas a[href="#/activo/{objetivo}"]'); pg.wait_for_timeout(80)
                        if k == 1: pg.click('[data-w="seguir"]')
                        if k == 2: pg.click(f'a[href="#/alertas/nueva?activo={objetivo}"]'); pg.wait_for_selector('#fw'); pg.fill('#um', str(round(ult * 1.1, 2))); pg.click('#fw [type=submit]'); pg.wait_for_timeout(100)
                        if k == 3: pg.click('[data-w="decidir"][data-v="descartada"]')
                    pg.wait_for_timeout(random.randint(30, 160))
                    if k == 0: pg.select_option('#r', cons)
                    pg.click('#listo'); pg.select_option('#fs [name=s]', str(random.randint(1, 7))); pg.click('#fs button')
                pg.select_option('#fq [name=persist]', random.choice(['conserva_equipo', 'conserva_servidor', 'se_pierden', 'no_se']))
                pg.select_option('#fq [name=volver]', random.choice(['marcador_url', 'buscarlo', 'se_abre_solo', 'no_se']))
                pg.fill('#fq [name=libre]', 'PRUEBA_TECNICA_BOT'); pg.click('#fq button')
            res = pg.evaluate('window.__resultados'); TR += res['R']; MM += res['mental']; errores3 += e
            if n == 1:
                nombres = []
                for bt in ('#e1', '#e2', '#e3'):
                    with pg.expect_download() as dl: pg.click(bt)
                    nombres.append(dl.value.suggested_filename)
                chk('14.3 descarga 3 CSV', len(set(nombres)) == 3, nombres)
        chk('14.3 8 BOT × 2 bloques × 4 tareas = 64 registros', len(TR) == 64, len(TR))
        chk('14.3 todas las tareas verificadas por estado', all(r['success'] == 1 for r in TR), [r for r in TR if not r['success']][:3])
        chk('14.3 contrabalanceo de orden AB/BA', {r['order'] for r in TR} == {'AB', 'BA'})
        chk('14.3 cada variante con ambos juegos', {(r['variant'], r['item_set']) for r in TR} == {('A', 'X'), ('A', 'Y'), ('B', 'X'), ('B', 'Y')})
        chk('14.3 sin errores JS', not errores3, errores3[:3])
        for nombre, filas in (('transferencia_tareas', TR), ('transferencia_modelo_mental', MM)):
            for r in filas: r['participant'] = 'BOT_' + r['participant']; r['fuente'] = 'PRUEBA_TECNICA_BOT'
            with open(os.path.join(D03, f'{P}_{nombre}_PRUEBA_TECNICA_BOT.csv'), 'w', newline='', encoding='utf-8-sig') as fh:
                w = csv.DictWriter(fh, fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)
        pg, e = nueva(); pg.goto(f(3)); pg.check('#fi [name=ok]'); pg.fill('#fi [name=n]', '2'); pg.click('#fi button'); pg.click('#go'); pg.wait_for_timeout(300); pg.screenshot(path=os.path.join(CAP, 'cap_14_3.png'))
        br.close()
finally:
    srv.terminate()
print(f'\nRESULTADO: {len(OK)}/{len(OK) + len(FAIL)} OK')
sys.exit(1 if FAIL else 0)
