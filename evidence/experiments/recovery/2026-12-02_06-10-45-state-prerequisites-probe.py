from pathlib import Path
import json, subprocess, tempfile

def git(root, *args, data=None):
    result = subprocess.run(['git', '-C', str(root), *args], input=data, capture_output=True)
    return {'exit': result.returncode, 'fields': result.stdout.decode('utf8').split('\0'),
            'stderr': result.stderr.decode('utf8')}

rows=[]
with tempfile.TemporaryDirectory(prefix='oneploom-ignore-probe-') as directory:
    base=Path(directory)
    for name, pattern, source in [
        ('root-directory','/.harness/\n','root'),
        ('children-only','/.harness/*\n','root'),
        ('absent-area','/.harness/\n','root'),
        ('parent-reincluded','/.harness/\n!/.harness/\n','root'),
        ('child-reincluded','/.harness/\n!/.harness/state/state.db\n','root'),
        ('local-exclude','/.harness/\n','local'),
        ('no-rule','','root'),
        ('forced-tracked','/.harness/\n','root'),
    ]:
        root=base/name;root.mkdir();assert git(root,'init','--quiet')['exit']==0
        target=root/'.gitignore' if source=='root' else root/'.git/info/exclude'
        target.write_text(pattern,encoding='utf8')
        if name!='absent-area':(root/'.harness').mkdir()
        if name=='forced-tracked':
            path=root/'.harness/state/state.db';path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b'fixture')
            assert git(root,'add','-f','--','.harness/state/state.db')['exit']==0
        tracked=git(root,'ls-files','--cached','-z','--','.harness')
        ignored=git(root,'check-ignore','--no-index','--verbose','--non-matching','-z','--stdin',data=b'.harness\0.harness/state/state.db\0')
        rows.append({'case':name,'tracked':tracked,'ignored':ignored})
print(json.dumps(rows,ensure_ascii=False,indent=2))
