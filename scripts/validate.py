"""Validate marketplace layout, role counts and bundled references."""
from pathlib import Path
import json, re, yaml
ROOT = Path(__file__).resolve().parents[1]
EXPECTED = dict(zip(('01-pm','02-sa','03-ux','04-dev','05-qa','06-ops'), (8,10,10,12,14,12)))
def validate():
    catalog=json.loads((ROOT/'.agents/plugins/marketplace.json').read_text())
    assert {e['name'] for e in catalog['plugins']} == set(EXPECTED)
    assert len(catalog['plugins']) == 6
    total=0
    for entry in catalog['plugins']:
        name=entry['name']; path=entry['source']['path']; assert path==f'./plugins/{name}'
        plugin=ROOT/path
        m=json.loads((plugin/'.codex-plugin/plugin.json').read_text())
        assert m['name']==name and m['skills']=='./skills/'
        assert re.fullmatch(r'\d+\.\d+\.\d+',m['version'])
        assert isinstance(m['interface']['capabilities'],list) and all(isinstance(x,str) for x in m['interface']['capabilities'])
        assert m['interface']['category']
        skills=list((plugin/'skills').iterdir()); assert len(skills)==EXPECTED[name]
        assert sum(s.name.endswith('-coordination') for s in skills)==1
        for s in skills:
            raw=(s/'SKILL.md').read_text(); match=re.match(r'^---\n(.*?)\n---\n',raw,re.S); assert match,s
            meta=yaml.safe_load(match[1]); assert set(meta)=={'name','description'} and meta['name']==s.name
            assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',s.name) and 0<len(meta['description'])<=1024
            assert len(raw.splitlines())<500 and 'TODO' not in raw
            ui=yaml.safe_load((s/'agents/openai.yaml').read_text()); assert ui['interface']['display_name']
            assert (s/'references/working-contract.md').read_bytes()==(ROOT/'shared/working-contract.md').read_bytes()
            assert not re.search(r'\b(?:Canopy|DAIA)\b',raw,re.I), s
            if s.name.endswith('-coordination'):
                assert (s/'references/result.schema.json').read_bytes()==(ROOT/'shared/handover-schemas/result.schema.json').read_bytes()
            total+=1
        print(f'{name}: {len(skills)} skills, manifest and references OK')
    assert total==66
    print(f'PASS: 6 plugins, {total} skills')
if __name__=='__main__': validate()
