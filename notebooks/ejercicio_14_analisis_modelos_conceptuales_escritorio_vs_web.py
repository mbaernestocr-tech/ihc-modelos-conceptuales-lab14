# # IHC · Semana 14 · Modelos conceptuales y diseño escritorio frente a web — caso «Investing AI»
# Interacción Hombre-Computador (202W0606) · FISI-UNMSM · 2026-II · Prof. E. D. Cancho-Rodríguez
# 
# **Qué analiza:** (A) el experimento de transferencia del modelo mental (14.3), (B) la auditoría real de 14 sitios financieros y (C) la auditoría en Chrome de tres versiones de Investing AI.
# 
# **Reglas:** los archivos `PRUEBA_TECNICA_BOT` solo comprueban que el flujo funciona; **no son datos de personas y no se interpretan**. LCP y CLS aquí son **de laboratorio**.

# 1) Librerías (ya vienen en Google Colab)
import io, os, glob, base64, zlib
import numpy as np, pandas as pd, matplotlib.pyplot as plt
pd.set_option('display.width', 200)
print('pandas', pd.__version__)

# ## Carga de datos
# 1.º busca sus CSV (carpeta actual o `../…D03 DATASETS`). 2.º si no los encuentra, usa la **copia de respaldo embebida**. Para analizar **sus** participantes, suba los CSV exportados por 14.3 y cambie `PATRON_TAREAS`.

# Copia de respaldo (comprimida) de los CSV de la semana
NOMBRES = {'tareas': '26.11.27.W14.T14_transferencia_tareas_PRUEBA_TECNICA_BOT.csv', 'mental': '26.11.27.W14.T14_transferencia_modelo_mental_PRUEBA_TECNICA_BOT.csv', 'web': '26.11.27.W14.T14_auditoria_web_vitals_responsive_sitios_reales.csv', 'versiones': '26.11.27.W14.T14_auditoria_versiones_investing_ai_Chrome.csv'}
RESPALDO = {'tareas': 'eNqtmc9u3DYQxu8F+g55AIYgOfyn3HaDHHppg8AB2l4EWcsgataSK2mLFPCb9ZBH6it0ZMvJOjui6IoHH4yF9zfkR34zH/3vP19uq35s6ua2akcWPt+Gvglt3VSs6w+hZ9fHrv7E/qr6Zvq8GcNNOYSRjdXwiY3NTShvBjac6joMA6uuq/bQteHAqnpsunZgoe+7fmCnIRzKj80wdv3fZdeXp/7I6o9V24Yj/nX4k/WhnnCHshrL01izD6fQjuHHH/a/XJVvhWS722NTVzV+ZxheHMKLMNR9g9/WdGy3Z/g5+5VdSaYM4C/i/kewQ3d9DGWNf8mAKaHsSylfKncl4BXYV9JwJf3v7O2792/2u/Lqzeuff3q9K5H4TKxiIO0Ztur7ahj7qmeGpFqhMlBxRUacU8fqj44pklhkWadmyj9sr/pue++uu7FrmSPgliuzabmK7dlvk7Ya1NlyQ3us6oC/UEjvTQYk6jqvF86Q81opsOOwbaNnMDA7S2vOwR+6/uZ0xIvY3fXh0OCVmb6H3HXPhSwyVKKZmY+2vt/5hyvcVMeym+7w3ZMt0WQhJq6FihWy3yFz/3C1DRSX8lPHveAeXAakYtrLJfkJP1GCQ5a1ovxeJ8tPVSK5BJuhEs1suvyWLMTHzW6tEPz84fYrWdDOTnisUujsRQYsHi9LOzuQVAMmAxW+7ydLzo7EIsv24s21LubshNsp4Cq+XEhoK/faghK0toSjKM2FtxmwuJ8LXZumgvUZqJO27kJbRxJdvHEmEtFJiiKmLbVcw4XYBFePtq1BXtq2I5E2fmcTkZNtL3ZtyiwslwYygIE5aZJtm66kyLIF2LWFSLVtqhDHtY+edp3QP+6vthFE16Y6hV877olIlB8W5afAxdqAmgieuna6/MSlA7F26RIrQfmN2DC0YSFWyS2FqMc8BnIhjxFKAE4t25RQ3/KYI52dpq507UQqnccMSfRxw0kkTnnMxJydWi6ORiIKN6lZG5YmMupIAU6kLgMWu7b2qRMZUnX8RJnkrO3hQltJEn2W7V3t2sQ4CDga2WIL/GvWNk9Go+WwhciVAd+kZu3n2TYYDlnAU9d2m2zbZtp1tO1Z8gTbdmQhLj4+2NSsrY1JGtrAcRdXwSZn7dk807I2eLSxHOCpa8OWpxaspIi7uU3N2ma+Af+zaxfYyOyWQr5l7ScvbSvOXuD6VQbs1LVpZyd8VgsO4DNQpzymL5xdk8SNt+ssa9tnZm0tuYhr61KztgKbrC1iV57SXGrWfuxmKdqqtYTvUrO2IrK2JokQt3CXmrXVfIYXtDUk3BqzBX6WtYkXcgoJHGSRARl9IXck2MXN0qVmbWvTuzYxP2iNEddmqARt2yfbNjFBacNlXAufnLWf/PNrOWtry5USGZDYtec5Me2pBcE2vuk+OWvrYsvQph2HLJVM/yBxG55asJDCbpL/LGub5KytPTfxnOJTs7YCIJ1dkVS3bde/Zm0QMiVr64JLozMQp6ytnvmKivDFTf4P7vX4gA==', 'mental': 'eNqtlE1OwzAQhfdI3MS1/JM4bndJ1QUbqFDZsLHcdIoslSSMnQrOxoIjcQUSCQGqWpNG3cSxMnqf572MP98/GovBla6xVSB7i65fG0DvfDBr2DnY/mzLGhHKQBBCi5XxAW2ApzeyRQAT4LX/0tVsYGNsMG0oybaFKsD1VXG3MkvGSU6q2ngg7Htd3j8sitysFvPbm3luujIimFATziciWzE5k2rGFZWpeDxS+6tbkLKuPODeGnhpXVOfR9BUqWmMII4SPBi7RjC+3tWDQIJTrdM4KO9lGwedjRXhIxiSSq5jDDkqBpFSplVc949J/dNtauwY69aXFoceP6NK8BgmOYF5tlja7tW0uBuEkoxm/6EO0hhulxRUsiQmno6KQSaUZyyuW4zRVVSz6JSpTnesGdMuVBYXz4+GOpyRcMpldIizE4yz/s9E0Czuf3aZuyJJqeDRfvRhIGdPQKIpizejL+LZlKanro4vnEjk3g==', 'web': 'eNqVVstuGzcU3RvwPxBadHWlDDlPCcgiStwmre2osWs0K4Ezoi1Go6EwM5IcIIu2WXXVVZtNt120aYGumwAF4k8xkm1/oYejh61oXLgSIIkcijzn3nPu5T9v/i50qQ3l6kybjKZ5SqcqGcr+0OSyn5pEpqSKUg4MjU2pZ4aGZTmhUpfT1FAqszOaaTWfmLzsj1UpKU0m/XFBSVpQauTA/p6owvRHMb5LneAUVdBAFbHJB6o/Oe+7gbMxDoNoY8zdIKDYlPaPfZWlMsH3TBc6TrGTiZ8pi6vA8ZnJhUerJYXO+sNcnfZzBRKAOhjLfNTP5IyGnMYy06dgRsW8b8kXZW5Jluq8NP1UZbs73ZN96u1VfIvOnTvz+bwVz9JWYsatibpDwhFBk/OmCI6F6Aiv4zr0+AvCvEMPzVixz1SmcpmyJrM7AWpjrgfl8O5AzXSimtWA2FhnejwdNwtEWt3lLQdT8vzjqWmh8mosQfpuZhrke+2AeIuHLvmh71PIgzZxYOA+tatPO+G6xD3iFJKDdxhxd3fn6ODkY17FeNY6M3E9Ly9Y8zqaTlSus1JlA5UlWrKBStmByhOEDr/ZiUxNrgpQxiH47KWylKcmHy9W7lVCYj2VT2VmEJLmRNVHBUEptUxXIWjgdKjEaTlckOs5oBT5HomoouXYp3bgegS+1UybByFSeP9JbyuHST65iazfca6SaPHdlLWP8LUcIGxHkUXoA0fA2ySCEJA5kC0wRpwwy0ksx1gUIBndo61kxMXN+DjfFBliDOtBZXYjAN47qgW8HU/hAljLDwCoHQqg9d1KPos3d9rkA61V0nLKc3kV0a2AzrSMk4n1RQ1e+HGFtyuzpFLJ/fzi14EuTaUJiOHiL/aCnWhp9751wLecQ6wYQpujZmmap7qsTCJE4NmcwAbCR/TDtk9BuOLIFxmxCeIVTS8I4I9H0Hcey2x0naheTdanxQ3XNNd/B6kF5Womk7b0IVFXpJvs6iikDqc1amhuRwPmd3EQb0Fh1A4EtB/6Vv6guaAGDQpLCVXAyg2e8UMPyeue3FucvWWKeCbrmflXzPZSVu1QKjaQLJUs1iqbqUxj9IJd23xJ5pbG8QLPkhFhaN3iB7BxBNztlVF4aAkSShx5VZq4E3qQ4lM5NIZ9qjMEWdGjw+M1o9PFXOu5XVErzKCDzK94NTZ2ssWrNMmIHaBbqJLt65ki9uXUlNAm607RVlRRsE/W6w/VvGig6zS/OrplMXO90JrPQR0T4CKgyyhARQ/WVsODKpnuUpse1lllztCxdHZmOW0wtjnU15/WMPY5HT5mJxff7j96cI8aD4+Pe8xzXGJVz2P2x8Uftq2zd6/fvWlQzWt35/Dp0d7WydnzQtUeGnacK/8fD6tYsacmHy1DvHeOq0Z2piCfamOV3SqCW95vUNTmVUhRylwhBMzttFGDhb8SESTFUYyEDeaiHguX7+583vt6i86zyTnY4KuGD4/WfD68+uXDz7+//+Gn929//PD9N5ff/Xn58vXly7eXL1/RM3mbMlypPxS2sVlsXERIuhsIVCu+Ur/AbYjbNu6sO4cfigidQ04Heh3BLRKFfayWTzGq4QLh/ZcgLMdrkriXJFb3D+B3NbhRH113C0nsVnemOK+BcK269GQu2cwkF7/BgbFLk7LZfXLriij4otJzFAp7geRtD62NO+v8hxRVfuLLqIpwWellguujYt3cjFRe1LhqvSZeLKlVetTh7mZnfsFqtmf7+/f/h8o3LoJ+xTJaFg5PuPZ6h9td6K1vQdA4Kr9Hiz7A0esiKOVfwbKMJQ==', 'versiones': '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'}
PATRON_TAREAS = None   # p. ej. 'S14_transferencia_tareas_P*.csv' para sus participantes

def cargar(clave, patron=None):
    for base in ['.', '/content'] + ['../datos', '../datos/simulados']:
        rutas = sorted(glob.glob(os.path.join(glob.escape(base), patron or NOMBRES[clave])))
        if rutas:
            print(f'[{clave}] {len(rutas)} archivo(s) de {base}')
            return pd.concat([pd.read_csv(r, encoding='utf-8-sig') for r in rutas], ignore_index=True)
    if patron:
        raise FileNotFoundError(f'No se encontró {patron}')
    print(f'[{clave}] usando la copia de respaldo embebida')
    return pd.read_csv(io.BytesIO(zlib.decompress(base64.b64decode(RESPALDO[clave]))), encoding='utf-8-sig')

tareas = cargar('tareas', PATRON_TAREAS)
mental = cargar('mental', 'S14_transferencia_modelo_mental_P*.csv' if PATRON_TAREAS else None)
web = cargar('web'); ver = cargar('versiones')

# ## A. Transferencia del modelo mental
# Contrato de datos: se detiene si faltan columnas.

NECESARIAS = {'participant','order','block','variant','item_set','task','time_ms','success','actions','errors','used_history_or_url','seq'}
faltan = NECESARIAS - set(tareas.columns)
assert not faltan, f'Faltan columnas: {sorted(faltan)}'
ES_BOT = tareas['participant'].astype(str).str.startswith('BOT_').any()
AVISO = '*** PRUEBA TÉCNICA BOT: comprueba el flujo; NO se interpreta ***' if ES_BOT else 'Datos capturados por el equipo: describa, no generalice con muestras pequeñas'
print(AVISO)
print('participantes:', tareas.participant.nunique(), '| registros:', len(tareas), '| órdenes:', tareas.drop_duplicates('participant').order.value_counts().to_dict())

def wald_ajustado(x, n, z=1.96):
    # Intervalo de Wald ajustado (Agresti-Coull) para proporciones con muestras pequeñas
    p = (x + z*z/2) / (n + z*z); m = z*np.sqrt(p*(1-p)/(n + z*z))
    return max(0, p-m), min(1, p+m)

filas = []
for (v, t), g in tareas.groupby(['variant','task']):
    lo, hi = wald_ajustado(g.success.sum(), len(g))
    filas.append(dict(variante=v, tarea=t, n=len(g), exito=g.success.mean(), ic95=f'{lo:.2f}–{hi:.2f}', mediana_s=g.time_ms.median()/1000,
                      errores=g.errors.mean(), acciones=g.actions.mean(), SEQ_mediana=g.seq.median()))
resumen = pd.DataFrame(filas); print(AVISO); print(resumen.round(2).to_string(index=False))

# Canales usados por variante: ¿qué estrategia siguió cada quien?
can = tareas.assign(canal=tareas.channels.fillna('').str.split('|')).explode('canal')
can = can[can.canal != '']
tabla = can.pivot_table(index='canal', columns='variant', values='task', aggfunc='count', fill_value=0)
print(tabla)
ax = tabla.plot(kind='barh', figsize=(8,4), color=['white','0.55'], edgecolor='black')
ax.set_title('Tareas en las que apareció cada canal' + (' — PRUEBA TÉCNICA BOT' if ES_BOT else '')); ax.set_xlabel('n de tareas')
plt.tight_layout(); plt.savefig('fig_14_canales.png', dpi=150); plt.show()

# Comparación pareada por persona (B − A) y orden de presentación
par = tareas.groupby(['participant','variant']).time_ms.median().unstack()/1000
par['B_menos_A_s'] = par.B - par.A
print(par.round(2).head(10))
print('Mediana de la diferencia (s):', round(par.B_menos_A_s.median(), 2))
if len(par) >= 6 and not ES_BOT:
    from scipy.stats import wilcoxon
    print(wilcoxon(par.A, par.B))
else:
    print('No se aplica prueba estadística (datos BOT o menos de 6 personas).')

# Modelo mental: ¿acertó qué pasa al recargar? (respuesta correcta en este prototipo: se pierden)
print(AVISO)
print(mental.groupby('variant').persist_correct.agg(['count','sum','mean']).round(2))
print(pd.crosstab(mental.persist_belief, mental.variant))

# ## B. Auditoría real de 14 sitios financieros (portada, un día, un equipo)
# Umbrales de Google para el **percentil 75 de campo**: LCP bueno ≤ 2,5 s y pobre > 4 s; CLS bueno ≤ 0,1 y pobre > 0,25. Aquí se usan solo como **referencia** para una medición de laboratorio. Las filas NO VÁLIDA no se promedian.

ok = web[web.estado=='OK'].copy()
print(f'Válidos: {len(ok)} de {len(web)}')
print(web[web.estado!='OK'][['sitio','motivo']].to_string(index=False))
def clase(v, bueno, pobre): return 'bueno' if v <= bueno else ('pobre' if v > pobre else 'mejorar')
ok['LCP_ref'] = ok.lcp_ms.apply(lambda v: clase(v, 2500, 4000)); ok['CLS_ref'] = ok.cls.apply(lambda v: clase(v, .1, .25))
cols = ['sitio','region','lcp_ms','LCP_ref','cls','CLS_ref','peso_kb','desborde_px_360','objetivos_menor24','manifest']
print(ok[cols].sort_values('cls').to_string(index=False))
print('\nMedianas por región:'); print(ok.groupby('region')[['lcp_ms','cls','peso_kb']].median().round(3))
print('Sitios con desborde horizontal a 360 px:', int((ok.desborde_px_360 > 1).sum()), '| con manifiesto:', int(ok.manifest.sum()))

fig, ax = plt.subplots(1, 2, figsize=(12,4.8))
o = ok.sort_values('cls'); ax[0].barh(o.sitio, o.cls, color='white', edgecolor='black'); ax[0].axvline(.1, ls='--', c='black'); ax[0].axvline(.25, ls=':', c='black')
ax[0].set_title('CLS de laboratorio (-- 0,1  ·· 0,25)')
o = ok.sort_values('lcp_ms'); ax[1].barh(o.sitio, o.lcp_ms/1000, color='0.7', edgecolor='black'); ax[1].axvline(2.5, ls='--', c='black'); ax[1].set_title('LCP de laboratorio (s)')
plt.tight_layout(); plt.savefig('fig_14_web_vitals.png', dpi=150); plt.show()

# ## C. Tres versiones de Investing AI en Chrome (servidas en local, carga inicial)

res = ver.groupby(['version','ancho']).agg(paginas=('pagina','count'), errores_js=('errores_js','sum'), con_desborde=('desborde', lambda s: int((s>1).sum())),
        violaciones_axe=('axe_reglas','sum'), cls_mediana=('cls','median'), cls_max=('cls','max'), paginas_cls_pobre=('cls', lambda s: int((s>.25).sum())), manifiestos=('manifest','sum'))
print(res.round(3).to_string())

o = ver[(ver.version=='version_B_original') & (ver.ancho==1366)].sort_values('cls')
plt.figure(figsize=(9,5)); plt.barh(o.pagina, o.cls, color='white', edgecolor='black'); plt.axvline(.1, ls='--', c='black'); plt.axvline(.25, ls=':', c='black')
plt.title('Versión más completa: CLS de laboratorio por página (1366 px)'); plt.tight_layout(); plt.savefig('fig_14_cls_investing.png', dpi=150); plt.show()

# ## Cierre
# 1. Escriba una recomendación **condicionada** («para la tarea X, en el contexto Y…») con evidencia de **sus** participantes.
# 2. Elija tres mejoras para su Investing AI a partir de la sección C y diga cómo las volverá a medir.
# 3. Declare el uso de IA y los límites.
