"""Adds the 'Your maths tools' lesson (ruler, protractor, compasses, set square: how to read and use them) to the first topic of every module that draws:
as the first board of 'Watch and learn' and as step pictures in the revision notes.   add(grade, module id, NT, RV, FRAMES) is called by mathmod.assemble."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
TOOLS = {(7, '4-2'), (8, '4-1'), (8, '4-3'), (8, '3-1'), (9, '4-2'), (9, '4-3'), (9, '4-4')}
def add(grade, ID, NT, RV, FRAMES):
    if (grade, ID) not in TOOLS: return
    import instruments, mathdraw
    from revision import Q, FIG
    bd = instruments.tools_board(); cut = os.path.join(HERE, '..', 'art', 'web', 'cut')
    fr = mathdraw.frames(bd, 'tools_g%d' % grade, cut, box=(30, 96, 1250, 500))
    FRAMES[bd['title']] = [n for n, _, _ in fr]
    NT['t1'] = [bd] + list(NT['t1'])
    imgs = [(n, 'Step %d' % (i + 1), say) for i, (n, short, say) in enumerate(fr[1:], 0)]
    RV['t1'] = list(RV['t1']) + [Q('How to use your maths tools', *[dict(FIG('Tools %d-%d' % (j + 1, min(j + 2, len(imgs))), *imgs[j:j + 2]), big=True) for j in range(0, len(imgs), 2)])]
