# Agenda Euskal Herria

Prototipo de una agenda de actividades de Euskadi, Navarra e Iparralde, en euskera, castellano y francés.

- `docs/`: la web tal como se ve. Es una página estática, sin servidor.
- `fuente/`: la plantilla (`page.html`), los textos en tres idiomas (`t.psv`) y `build.py`, que genera `docs/index.html`.
- `datos/`: las actividades de la muestra y la autoría de cada foto.

Para regenerar la web: `python3 fuente/build.py`

`wrangler.jsonc` indica a Cloudflare que publique `docs/` tal cual, sin compilar nada. Al conectar el repositorio en Cloudflare, cada cambio en `main` actualiza la web.

## Fuentes

- Actividades: [Kulturklik](https://datos.gob.es/en/catalogo/a16003011-agenda-cultural-proximos-eventos1), Gobierno Vasco, Open Data Euskadi, CC BY 4.0. Muestra fija de 66 actividades, consultada el 27 de diciembre de 2026.
- Fotos: Flickr, a través de Open Images, con licencia [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). Están recortadas y son orientativas. La autoría y el enlace de cada una están en `datos/fotos.json` y en la propia web.

Los resúmenes y las traducciones se han redactado con IA y están sin revisar.
