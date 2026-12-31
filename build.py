# Собирает index.html и файлы из models/ в одну страницу letter.html: python3 build.py
import base64, pathlib
here = pathlib.Path(__file__).parent
page = (here / 'index.html').read_text()
data = ''.join(f'<script type="text/plain" id="{n}">{base64.b64encode((here / "models" / n).read_bytes()).decode()}</script>\n' for n in ('owl.glb', 'palm.glb', 'drago.glb', 'teide.webp', 'castle.webp'))
at = page.rindex('<script>')
(here / 'letter.html').write_text(page[:at] + data + page[at:])
