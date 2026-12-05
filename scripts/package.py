"""Build one ZIP per plugin, with manifest at archive root."""
from pathlib import Path
import json, zipfile
from validate import validate, ROOT, EXPECTED

def package():
    validate(); out=ROOT/'dist'; out.mkdir(exist_ok=True)
    for name in EXPECTED:
        folder=ROOT/'plugins'/name
        version=json.loads((folder/'.codex-plugin/plugin.json').read_text())['version']
        archive=out/f'{name}-v{version}.zip'
        with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
            for f in sorted(folder.rglob('*')):
                if f.is_file(): z.write(f,f.relative_to(folder))
        with zipfile.ZipFile(archive) as z: assert z.testzip() is None and '.codex-plugin/plugin.json' in z.namelist()
        print(archive)
if __name__=='__main__': package()
