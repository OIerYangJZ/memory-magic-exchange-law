"""Validate and package the current local PRX Quantum submission.
Run with Python and pypdf after rebuilding; regenerate visual QA after changes.
"""
from pathlib import Path
import hashlib
import json
import re
import zipfile
from pypdf import PdfReader

BASE=Path(__file__).resolve().parents[1]
PROJECT=BASE.parents[1]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def text(p): return p.read_text(encoding='utf-8')
def normalize(s): return ' '.join(s.split())

metadata=json.loads(text(BASE/'submission_metadata.json'))
main=text(BASE/'source/manuscript/main.tex')
sm=text(BASE/'source/manuscript/supplement.tex')
for name in ('main','supplement'):
    assert (PROJECT/f'{name}.tex').read_bytes()==(BASE/'source/manuscript'/f'{name}.tex').read_bytes()
    assert metadata['source_snapshot'][f'{name}_sha256']==sha(PROJECT/f'{name}.tex')
for name in ('fig0_schematic.pdf','fig1_tube_counts.png','fig2_frontier_twopanel.png'):
    assert (PROJECT/name).read_bytes()==(BASE/'source/manuscript'/name).read_bytes()
abstract=re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}',main,re.S).group(1).strip()
assert abstract==text(BASE/'submission_forms/abstract_latex.txt').strip()
assert '\\' not in text(BASE/'submission_forms/abstract_plain.txt')
main_keys=set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',main))
sm_keys=set(re.findall(r'\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}',sm))
assert len(main_keys)==57 and sm_keys<=main_keys
assert 'ExchangeV2' in main_keys

assert metadata['primary_contact']['orcid']=='0000-0003-0105-9074'
assert metadata['primary_contact']['email']=='dengxiuhao@iqasz.cn'
assert metadata['previous_journal_submission'] is False
assert metadata['physh']['primary_concept']=='Quantum circuits'
for filename,field in [('data_availability.txt','data_availability'),('author_contributions.txt','author_contributions'),('ai_use_disclosure.txt','ai_use_disclosure'),('title.txt','title')]:
    assert text(BASE/'submission_forms'/filename).strip()==metadata[field]
contributions=re.search(r'\\section\*\{Author contributions\}(.*?)\\section\*\{Data availability\}',main,re.S).group(1)
ai=re.search(r'(Generative AI tools assisted.*?)\\end\{acknowledgments\}',main,re.S).group(1)
assert normalize(contributions)==metadata['author_contributions']
assert normalize(ai)==metadata['ai_use_disclosure']
counts={p.name:len(text(p).split()) for p in (BASE/'submission_forms').glob('*.txt')}
assert 145<=counts['popular_summary.txt']<=165
assert counts['journal_fit_100_words.txt']<=100
assert counts['novelty_100_words.txt']<=100
assert 300<=counts['cover_letter.txt']<=450

pdfs={}
for name,expected_pages in [('main',31),('supplement',15),('cover_letter',1)]:
    uploaded=BASE/'upload'/f'{name}.pdf'
    source=BASE/'source'/('cover_letter' if name=='cover_letter' else 'manuscript')
    assert uploaded.read_bytes()==(source/f'{name}.pdf').read_bytes()
    log=text(source/f'{name}.log')
    assert not re.search(r'undefined|multiply defined|Overfull',log,re.I)
    reader=PdfReader(uploaded)
    assert len(reader.pages)==expected_pages
    contents='\n'.join(p.extract_text() or '' for p in reader.pages)
    assert '??' not in contents
    first=normalize(reader.pages[0].extract_text()).replace(' ','')
    expected_authors=('Xiu-HaoDeng',) if name=='cover_letter' else ('JinzeYang','HaotongLuan','YangyangLi','Xiu-HaoDeng')
    for author in expected_authors:
        assert author in first,(name,author)
    if name=='main':
        for anchor in ('TABLE I.','TABLE II.','Retained information and restart','Grid-mean synthesis hypothesis','Conjecture 1 of v2'):
            assert anchor in normalize(contents),(name,anchor)
    if name=='cover_letter':
        assert 'dengxiuhao@iqasz.cn' in contents
    cross_files=set()
    for page in reader.pages:
        for ref in page.get('/Annots',[]):
            action=ref.get_object().get('/A')
            if action and action.get('/S')=='/GoToR':
                target=action.get('/F')
                if isinstance(target,dict): target=target.get('/F')
                cross_files.add(str(target))
    assert cross_files<={'main.pdf','supplement.pdf'}
    pdfs[name]={'pages':len(reader.pages),'bytes':uploaded.stat().st_size,'sha256':sha(uploaded),'unresolved_references':False,'overfull_boxes':False,'cross_document_files':sorted(cross_files),'warnings':[line.strip() for line in log.splitlines() if 'Warning' in line]}

invariants=json.loads(text(BASE/'audit/source_invariants.json'))
assert invariants['checks_passed']
for name in ('main','supplement'):
    assert invariants['files'][name]['sha256']==sha(PROJECT/f'{name}.tex')
visual=json.loads(text(BASE/'audit/narrative_visual_qa.json'))
assert visual['passed']
for name in ('main','supplement'):
    assert visual['pdf_sha256'][name]==sha(BASE/'upload'/f'{name}.pdf')
precision=json.loads(text(BASE/'audit/precision_conversion_check.json'))
assert precision['checks_passed']
for item in precision['benchmarks']:
    assert item['sha256']==sha(PROJECT/item['file'])
    assert item['resynthesis_at_corrected_strict_parameter_performed'] is False
review=metadata['narrative_revision']
assert review['review_model']=='gpt-6-astra' and review['reasoning_effort']=='max'
assert review['full_narrative_rounds']==2 and review['targeted_precision_followups']==1
for path in review['review_files']:
    assert (BASE/path).is_file()
final_review=text(BASE/'internal/gpt6_astra_max_precision_check.txt')
assert 'Status: Accepted.' in final_review
for name in ('main','supplement'):
    assert sha(PROJECT/f'{name}.tex') in final_review
report={'verified_on':'2026-10-14','checks_passed':True,'pdfs':pdfs,'bibliography':{'main_entries':len(main_keys),'supplement_entries':len(sm_keys),'all_supplemental_references_in_main':True},'word_counts':counts,'canonical_sources_match_submission':True,'abstract_field_matches_manuscript':True,'review_model':'gpt-6-astra','reasoning_effort':'max','independent_review_rounds':3,'full_narrative_rounds':2,'targeted_precision_followups':1,'review_status':'Accepted for narrative and semantic consistency, including final precision follow-up; no blockers remain.','source_invariants':invariants,'visual_review':visual,'precision_conversion':precision,'scope':'Build, narrative/semantic consistency, finite-field checks and packaging. No independent recertification of every proof, numerical enumeration or sampled word.'}
(BASE/'audit/validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

source_names=['main.tex','supplement.tex','main.aux','supplement.aux','fig0_schematic.pdf','fig1_tube_counts.png','fig2_frontier_twopanel.png','README_BUILD.txt']
source_zip=BASE/'source/manuscript_source.zip'
with zipfile.ZipFile(source_zip,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for name in source_names: z.write(BASE/'source/manuscript'/name,arcname=name)
with zipfile.ZipFile(source_zip) as z:
    assert z.testzip() is None
    for name in source_names: assert z.read(name)==(BASE/'source/manuscript'/name).read_bytes()
bundle_name='PRX_Quantum_submission_2026-10-14.zip'
def include(p):
    rel=p.relative_to(BASE).as_posix()
    if rel in {bundle_name,'MANIFEST_SHA256.txt'}: return False
    if rel in {'source/manuscript/main.pdf','source/manuscript/supplement.pdf','source/cover_letter/cover_letter.pdf'}: return False
    return p.suffix in {'.txt','.tex','.pdf','.png','.json','.diff','.ps1','.py','.zip','.aux'}
files=sorted(p for p in BASE.rglob('*') if p.is_file() and include(p))
(BASE/'MANIFEST_SHA256.txt').write_text('\n'.join(f'{sha(p)}  {p.relative_to(BASE).as_posix()}' for p in files)+'\n',encoding='utf-8')
bundle=BASE/bundle_name
with zipfile.ZipFile(bundle,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in files+[BASE/'MANIFEST_SHA256.txt']:
        z.write(p,arcname=BASE.name+'/'+p.relative_to(BASE).as_posix())
with zipfile.ZipFile(bundle) as z:
    assert z.testzip() is None
    for p in files: assert z.read(BASE.name+'/'+p.relative_to(BASE).as_posix())==p.read_bytes()
print(json.dumps({'checks_passed':True,'pdf_pages':{n:d['pages'] for n,d in pdfs.items()},'references':len(main_keys),'abstract_tex_tokens':counts['abstract_latex.txt'],'source_zip_bytes':source_zip.stat().st_size,'bundle_bytes':bundle.stat().st_size,'bundle_sha256':sha(bundle)},ensure_ascii=False))
