# Wraps build/*.glb into models/*.js so the game works by double-clicking the html (no server needed).
import base64, pathlib
for f in pathlib.Path('build').glob('*.glb'):
    b64 = base64.b64encode(f.read_bytes()).decode()
    out = pathlib.Path('models') / (f.stem + '.js')
    out.write_text('// Made by tools/pack.py from build/%s.glb\nwindow.GLB = window.GLB || {};\nwindow.GLB["%s"] = "%s";\n' % (f.stem, f.stem, b64))
    print(out, out.stat().st_size)
