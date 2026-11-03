"""Regenerate official test targets and task entries from hash-locked inputs."""
import argparse,ast,json
from pathlib import Path
from provenance import ROOT,check_source,config
DEVICES=('cpu','cuda','rocm','ascend')
def discover(lock):
    entries=[]
    for source in lock['files']:
        if '/tests/' in '/'+source and Path(source).name.startswith('test_') and source.endswith('.py'):
            entries.append(dict(id='test:'+source,group='tests',sources=[source]))
    if config()['library']=='datasets':
        import yaml
        tree=yaml.safe_load((ROOT/'upstream/snapshot/docs/source/_toctree.yml').read_text())
        def leaves(items):
            for item in items:
                if 'sections' in item:yield from leaves(item['sections'])
                elif 'local' in item:yield item
        group=next(item for item in tree if item['title']=='How-to guides')
        for item in leaves(group['sections']):
            if item['local'] in ('how_to','troubleshoot','repository_structure'):continue
            candidates=['docs/source/'+item['local']+ext for ext in ('.mdx','.md')]
            source=next(p for p in candidates if p in lock['files'])
            entries.append(dict(id='task:'+source,group='examples',sources=[source],official_title=item['title'],entry_kind='official-guide'))
    else:
        for source in lock['files']:
            if not source.startswith('bindings/python/examples/'):continue
            path=ROOT/'upstream/snapshot'/source
            if source.endswith('.ipynb'):
                notebook=json.loads(path.read_text())
                cells=[''.join(cell['source']) for cell in notebook['cells'] if cell['cell_type']=='code']
                runnable=False
                for cell in cells:
                    # Shell/IPython cells prepare inputs; Python cells demonstrate the API.
                    cell='\n'.join(line for line in cell.splitlines() if not line.lstrip().startswith(('!','%')))
                    try:tree=ast.parse(cell)
                    except SyntaxError:continue
                    runnable=runnable or any(isinstance(node,ast.Call) for node in ast.walk(tree))
                if not runnable:continue
                kind='official-notebook'
            elif source.endswith('.py'):
                tree=ast.parse(path.read_text())
                calls={node.func.attr if isinstance(node.func,ast.Attribute) else node.func.id if isinstance(node.func,ast.Name) else '' for node in ast.walk(tree) if isinstance(node,ast.Call)}
                if not calls & {'parse_args','print','train','train_from_iterator'}:continue
                kind='official-script'
            else:continue
            entries.append(dict(id='example:'+source,group='examples',sources=[source],entry_kind=kind))
    return sorted(entries,key=lambda x:(x['group']!='tests',x['sources'][0]))
def refresh(scope,entries):
    old={row['id']:row for row in scope['upstream_features']};wanted={row['id'] for row in entries}
    if set(old)-wanted:raise ValueError('Removed target needs explicit review')
    rows=[]
    for entry in entries:
        row=dict(old.get(entry['id'],{'backends':{d:{'status':'unverified'} for d in DEVICES}}))
        if any(c['status']!='unverified' for c in row['backends'].values()) and any(row.get(k)!=v for k,v in entry.items()):raise ValueError('Accepted target source change requires review')
        row.update(entry);rows.append(row)
    return dict(cases=scope.get('cases',[]),upstream_features=rows)
def check(update=False):
    lock=check_source();scope=json.loads((ROOT/'support/scope.json').read_text());expected=refresh(scope,discover(lock))
    if update:(ROOT/'support/scope.json').write_text(json.dumps(expected,indent=2,ensure_ascii=False)+'\n')
    elif scope!=expected:raise ValueError('Task discovery is stale; regenerate and review')
    return expected
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--update',action='store_true');a=p.parse_args();check(a.update)
