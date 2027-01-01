"""見本3の状況を再現する：書き手の下書き（c1）を元の文章とし、編集者が書き換えた後の章（見本3）に、読み直しの工程を行う。"""
import sys, shutil, tempfile
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/user/document/skill-study/skills/study-material/scripts')
import draft, gate, roles
S = Path('/tmp/claude-0/s/479490131189/scratchpad')
src = S / 'e2e/t1v3b_opus/repo/spec-kit-study'
run = sorted((src / '.draft').glob('run-*'))[-1]
root = Path(tempfile.mkdtemp(prefix='k9_'))
w = draft.setup(root, 'edit', src, [])
f = 'docs/13-templates.md'
base = {f: (run / 'candidates/c1/docs/13-templates.md').read_text(encoding='utf-8')}
target = {f: w / 'spec-kit-study' / f}
log = []
second, after = draft.recheck(w, 'spec-kit-study', target, base, roles.READER, 'opus', ['opus', 'fable'], lambda s: (print(s, flush=True), log.append(s)))
(S / 'k9/second.md').write_text(second, encoding='utf-8')
shutil.copy(target[f], S / 'k9/13-templates.after.md')
print(gate.passed(after[f]), gate.chars(target[f]), 'cost', round(roles.spent(), 1))
