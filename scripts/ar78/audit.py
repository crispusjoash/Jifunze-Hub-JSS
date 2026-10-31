"""Lists the words of every composed sentence that cannot be traced to a lexicon entry (after removing the prefixes
و ف ب ل ال and the possessive/pronoun suffixes ي ك ه ها نا).  Run after editing sents.py or lex*.tsv."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fetch_check import norm, load_lex
from sents import S

def forms():
    out = set()
    for r in load_lex():
        n = norm(r['ar'])
        out.add(n)
        for t in n.split(): out.add(t)
    return out

PRE = ['وبال', 'وال', 'بال', 'كال', 'فال', 'لل', 'ال', 'و', 'ف', 'ب', 'ل']
SUF = ['', 'ي', 'ك', 'ه', 'ها', 'نا', 'ني', 'تي', 'تك', 'ا', 'ان']

def trace(tok, F):
    cands = {tok}
    for p in PRE:
        if tok.startswith(p) and len(tok) > len(p) + 1: cands.add(tok[len(p):])
    for c in list(cands):
        for s in SUF:
            if s and c.endswith(s) and len(c) > len(s) + 1: cands.add(c[:-len(s)])
        if c.endswith('ة') or c.endswith('ه'): cands.add(c[:-1])
        cands.add(c + 'ه')
        if c.endswith('ت'): cands.add(c[:-1] + 'ه')   # sadiqati -> sadiqa (ة)
        if c.endswith('ات'): cands.add(c[:-2] + 'ه')
        if c.endswith('تي'): cands.add(c[:-2] + 'ه')
        if c.startswith('ا') or c.startswith('ي') or c.startswith('ت') or c.startswith('ن'):
            cands.add(c[1:])
    return [c for c in cands if c in F]

def main():
    F = forms(); bad = {}
    for k, (ar, tr, en) in S.items():
        for tok in re.sub(r'[^\w\s]', ' ', norm(ar)).split():
            if not trace(tok, F): bad.setdefault(tok, []).append(k)
    for t, ks in sorted(bad.items()): print(t, ks[:4])
    print(len(bad), 'untraced tokens in', len(S), 'sentences')

if __name__ == '__main__': main()
