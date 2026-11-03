"""Offline contracts for immutable inputs, selection and generated evidence."""
import copy,hashlib,json,subprocess,sys
from pathlib import Path
from types import SimpleNamespace
import pytest
import provenance,catalog,validation_report
from run_upstream_tests import select,real_pass
from benchmark import positive
ROOT=Path(__file__).resolve().parents[1]

def test_official_scope_is_complete_and_current():
    lock=provenance.check_source();scope=catalog.check()
    assert scope['upstream_features']
    names=json.loads((ROOT/'support/tasks.json').read_text())
    tasks=validation_report.make_tasks(scope,lock,names)
    results=json.loads((ROOT/'support/results.json').read_text())
    assert tasks[0]['id']=='unit-tests'
    states={case['status'] for row in scope['upstream_features'] for case in row['backends'].values()}
    assert states<=validation_report.STATES
    validation_report.validate(tasks,results)

@pytest.mark.parametrize('mutation',['change','extra','missing','symlink'])
def test_snapshot_changes_are_rejected(tmp_path,monkeypatch,mutation):
    root=tmp_path/'upstream/snapshot';root.mkdir(parents=True);p=root/'source.py';p.write_text('original')
    lock={'version':'1','files':provenance.inventory(root)};(tmp_path/'upstream/lock.json').write_text(json.dumps(lock));(tmp_path/'compatibility.json').write_text(json.dumps({'version':'1'}));monkeypatch.setattr(provenance,'ROOT',tmp_path)
    if mutation=='change':p.write_text('changed')
    elif mutation=='extra':(root/'extra').write_text('extra')
    elif mutation=='missing':p.unlink()
    else:(root/'link').symlink_to(p)
    with pytest.raises(ValueError):provenance.check_source()

@pytest.mark.parametrize('mutation',['change','extra','missing'])
def test_installed_wheel_full_payload_is_bound(tmp_path,monkeypatch,mutation):
    package=tmp_path/'installed/lib';package.mkdir(parents=True);p=package/'__init__.py';p.write_text('original');(package/'native.so').write_bytes(b'fixed binary')
    root=tmp_path/'repo';(root/'upstream').mkdir(parents=True)
    expected={'lib/'+k:v for k,v in provenance.inventory(package).items()}
    (root/'upstream/wheel.json').write_text(json.dumps({'sha256':'wheel','package_payload':expected}));(root/'compatibility.json').write_text(json.dumps({'library':'lib','module':'lib','version':'1'}));monkeypatch.setattr(provenance,'ROOT',root)
    monkeypatch.setattr(provenance.importlib.util,'find_spec',lambda _:SimpleNamespace(origin=str(p)));monkeypatch.setattr(provenance.md,'version',lambda _:'1')
    assert provenance.installed()['wheel_sha256']=='wheel'
    if mutation=='change':(package/'native.so').write_bytes(b'changed binary')
    elif mutation=='extra':(package/'extra.py').write_text('extra')
    else:p.unlink()
    with pytest.raises(ValueError):provenance.installed()

@pytest.mark.parametrize('mutation',['change','extra','missing'])
def test_framework_proof_checks_bytes_not_directory_names(tmp_path,monkeypatch,mutation):
    root=tmp_path/'repo';(root/'upstream').mkdir(parents=True);base=tmp_path/'same-commit-in-name';(base/'jittor').mkdir(parents=True);p=base/'jittor/__init__.py';p.write_text('fixed source')
    (root/'upstream/framework.json').write_text(json.dumps({'commit':'fixed','package_files':{'jittor/__init__.py':hashlib.sha256(p.read_bytes()).hexdigest()}}));(root/'compatibility.json').write_text(json.dumps({'core_commit':'fixed'}));monkeypatch.setattr(provenance,'ROOT',root)
    monkeypatch.setattr(provenance.md,'distribution',lambda _:SimpleNamespace(locate_file=lambda _:base))
    provenance.framework()
    if mutation=='change':p.write_text('arbitrary source')
    elif mutation=='extra':(base/'jittor/extra.py').write_text('extra')
    else:p.unlink()
    with pytest.raises(ValueError):provenance.framework()

@pytest.mark.parametrize('node',['../tests/test_x.py','/tests/test_x.py','tests/../x.py','tests/unknown.py'])
def test_official_paths_cannot_escape_or_invent_targets(node):
    with pytest.raises(ValueError):select([node],{'test_root':'','files':{'tests/test_x.py':'hash'}})

def test_official_test_data_is_staged_with_hashes(tmp_path):
    from run_upstream_tests import stage_data
    source=tmp_path/'data';source.mkdir();(source/'vocab.txt').write_text('v');(source/'nested').mkdir()
    tree=tmp_path/'python';tree.mkdir()
    staged=stage_data(source,tree)
    assert (tree/'tests/data/vocab.txt').read_text()=='v'
    assert staged=={'vocab.txt':hashlib.sha256(b'v').hexdigest()}
    with pytest.raises(ValueError,match='Data directory is missing'):stage_data(tmp_path/'missing',tree)
    empty=tmp_path/'empty';empty.mkdir()
    with pytest.raises(ValueError,match='Data directory is empty'):stage_data(empty,tree)

def test_full_suite_covers_the_official_test_inventory():
    lock=provenance.check_source();prefix=lock['test_root']
    expect={path[len(prefix):] for path in lock['files']
            if '/tests/' in '/'+path and Path(path).name.startswith('test_') and path.endswith('.py')}
    assert set(provenance.config()['suites']['full'])==expect
    assert len(expect)==17


@pytest.mark.parametrize('outcome,xfail',[('skipped',None),('failed',None),('passed','expected')])
def test_skips_and_xfails_are_not_real_passes(outcome,xfail):
    assert not real_pass([{'when':'call','outcome':outcome,'wasxfail':xfail}])

def test_new_targets_stay_unverified_and_removals_require_review():
    scope={'cases':[],'upstream_features':[]};entry={'id':'new','group':'tests','sources':['tests/test_new.py']}
    fresh=catalog.refresh(scope,[entry]);assert all(c['status']=='unverified' for c in fresh['upstream_features'][0]['backends'].values())
    with pytest.raises(ValueError):catalog.refresh(fresh,[])

@pytest.mark.parametrize('number',['0','-1'])
def test_benchmark_requires_actual_work(number):
    with pytest.raises(Exception):positive(number)

def test_support_and_validation_are_current_and_all_anchors_exist():
    subprocess.run([sys.executable,str(ROOT/'tools/support_matrix.py')],check=True)
    scope=catalog.check();lock=provenance.check_source();tasks=validation_report.make_tasks(scope,lock,json.loads((ROOT/'support/tasks.json').read_text()))
    for suffix in ('','.en'):
        matrix=(ROOT/'docs'/('support'+suffix+'.md')).read_text();ledger=(ROOT/'docs'/('validation'+suffix+'.md')).read_text()
        for task in tasks:
            anchor=validation_report.anchor(task['id'])
            assert matrix.count('(validation'+suffix+'.md#'+anchor+')')==4
            assert '<a id="'+anchor+'"></a>' in ledger

def test_inert_package_has_no_patch_registration():
    import tomllib
    config=tomllib.loads((ROOT/'pyproject.toml').read_text())
    assert not config['project'].get('entry-points')
    assert config['project']['optional-dependencies']['compat']


def test_native_reference_rejects_shim_environment(monkeypatch):
    from _runtime import runtime
    monkeypatch.setenv('JITTOR_TORCH_SHIM','1')
    with pytest.raises(ValueError,match='Reference inherits shim'):
        with runtime('torch'):pass


def test_native_reference_rejects_loaded_jittor(monkeypatch):
    from _runtime import runtime
    monkeypatch.delenv('JITTOR_TORCH_SHIM',raising=False)
    monkeypatch.setitem(sys.modules,'torch',SimpleNamespace())
    monkeypatch.setitem(sys.modules,'jittor',SimpleNamespace())
    with pytest.raises(ValueError,match='Reference is contaminated'):
        with runtime('torch'):pass


def test_candidate_rejects_native_tensor_owner(monkeypatch):
    import _runtime
    monkeypatch.setenv('JITTOR_TORCH_SHIM','0')
    monkeypatch.setattr(_runtime,'framework',lambda:'fixed-hash')
    monkeypatch.setitem(sys.modules,'torch',SimpleNamespace(Tensor=type('NativeTensor',(),{})))
    monkeypatch.setitem(sys.modules,'jittor',SimpleNamespace(Var=type('JittorVar',(),{})))
    with pytest.raises(ValueError,match='Candidate Tensor is not Jittor'):
        with _runtime.runtime('jittor'):pass


def test_vllm_template_is_task_first_and_preserves_execution_details():
    lock=provenance.check_source();scope=catalog.check()
    names=json.loads((ROOT/'support/tasks.json').read_text())
    results=json.loads((ROOT/'support/results.json').read_text())
    tasks=validation_report.make_tasks(scope,lock,names)
    for english in (False,True):
        support=validation_report.support(tasks,results,english)
        ledger=validation_report.validation(tasks,results,english)
        assert 'NVIDIA / CUDA' in support and 'AMD / ROCm' in support
        assert '## ' not in support
        host_label='Host tooling checks:' if english else 'Host 工具检查：'
        assert ledger.index('<a id="unit-tests">') < ledger.index('<a id="execution-results">') < ledger.index(host_label)
        for key,run in results['official_runs'].items():
            assert ledger.index('<a id="execution-'+validation_report.anchor(key)+'">') < ledger.index(host_label)
            assert all(node in ledger for node in run.get('collected',[]))
            for field in ('scope','selection','assertions'):
                if run.get(field):assert validation_report.inline(run[field]) in ledger


def test_official_python_examples_include_visualization_notebook():
    lock=provenance.check_source();rows=catalog.discover(lock)
    path='bindings/python/examples/using_the_visualizer.ipynb'
    row=next(row for row in rows if row['sources']==[path])
    assert row['group']=='examples' and row['entry_kind']=='official-notebook'
    assert set(row['sources'])<=set(lock['files'])
    scope=catalog.refresh({'cases':[],'upstream_features':[]},rows)
    new=next(row for row in scope['upstream_features'] if row['sources']==[path])
    assert all(claim['status']=='unverified' for claim in new['backends'].values())

def test_every_official_example_has_a_runner_and_fixture_contract():
    from run_official_example import FIXTURES,HANDLERS,OFFICIAL_SHA256
    lock=provenance.check_source()
    examples={row['sources'][0] for row in catalog.discover(lock) if row['group']=='examples'}
    assert examples==set(HANDLERS)==set(FIXTURES)
    assert all(isinstance(names,list) for names in FIXTURES.values())
    assert set(OFFICIAL_SHA256)<={name for names in FIXTURES.values() for name in names}
    assert all(len(value)==64 and int(value,16)>=0 for value in OFFICIAL_SHA256.values())


def test_full_verification_requires_complete_evidence():
    source='examples/x.py'
    lock={'repository':'repo','commit':'fixed','files':{source:'hash'}}
    names={source:{'zh':'示例','en':'Example'}}
    def cases(status,limitations=None,claim_limitations=None):
        row={'id':'example:'+source,'group':'examples','sources':[source],'backends':{d:{'status':'unverified'} for d in validation_report.DEVICES}}
        row['backends']['cpu']={'status':status,'run_id':'run'}
        if claim_limitations:row['backends']['cpu']['limitations']=claim_limitations
        if limitations:row['limitations']=limitations
        return validation_report.make_tasks({'cases':[],'upstream_features':[row]},lock,names)[1]['cases']
    complete=cases('supported')
    assert validation_report.status(complete,'cpu')=='verified'
    assert validation_report.label('verified',False)=='验证'
    assert validation_report.status(cases('bounded_pass'),'cpu')=='partial'
    assert validation_report.status(cases('supported','uncovered part'),'cpu')=='partial'
    assert validation_report.status(cases('supported',claim_limitations='uncovered part'),'cpu')=='partial'
    assert validation_report.status(complete,'cuda')=='unverified'


def test_accelerator_cells_are_not_applicable_with_bilingual_reason():
    reason='主机侧文本/分词工作流，官方 guide 不涉及张量设备放置 / Host-side text/tokenization workflow; the official guide documents no tensor device placement'
    def row(index):
        item={'id':'test:tests/test_%d.py'%index,'group':'tests','sources':['tests/test_%d.py'%index],'backends':{d:{'status':'unverified'} for d in validation_report.DEVICES}}
        for device in ('cuda','rocm','ascend'):item['backends'][device]={'status':'not_applicable','scope':reason}
        return item
    lock={'repository':'repo','commit':'fixed','files':{'tests/test_1.py':'h','tests/test_2.py':'h'}}
    tasks=validation_report.make_tasks({'cases':[],'upstream_features':[row(1),row(2)]},lock,{})
    cases=tasks[0]['cases']
    assert all(validation_report.status(cases,device)=='not_applicable' for device in ('cuda','rocm','ascend'))
    assert validation_report.label('not_applicable',False)=='不适用'
    assert validation_report.label('not_applicable',True)=='Not applicable'
    for english in (False,True):
        ledger=validation_report.validation(tasks,{'official_runs':{}},english)
        assert ledger.count(reason)==3
        assert ('All 2 cases' if english else '全部 2 项') in ledger
    broken=copy.deepcopy(row(1));del broken['backends']['cuda']['scope']
    tasks_without_reason=validation_report.make_tasks({'cases':[],'upstream_features':[broken,row(2)]},lock,{})
    with pytest.raises(ValueError,match='Not applicable requires a reason'):
        validation_report.validate(tasks_without_reason,{'official_runs':{}})


def test_device_claims_require_matching_candidate_records():
    source='examples/x.py'
    row={'id':'example:'+source,'group':'examples','sources':[source],'backends':{d:{'status':'unverified'} for d in validation_report.DEVICES}}
    row['backends']['cpu']={'status':'supported','run_id':'run'}
    scope={'cases':[],'upstream_features':[row]}
    tasks=validation_report.make_tasks(scope,{'repository':'repo','commit':'fixed','files':{source:'hash'}},{source:{'zh':'示例','en':'Example'}})
    with pytest.raises(ValueError,match='Missing execution record'):
        validation_report.validate(tasks,{'official_runs':{}})
    validation_report.validate(tasks,{'official_runs':{'run':{'backend':'jittor','device':'cpu','exit_code':0}}})
    rejected=[{'backend':'host','device':'cpu','exit_code':0},{'backend':'jittor','device':'cuda','exit_code':0},{'backend':'jittor','device':'cpu','exit_code':1}]
    for run in rejected:
        with pytest.raises(ValueError,match='Accepted record is not matching candidate execution'):
            validation_report.validate(tasks,{'official_runs':{'run':run}})
