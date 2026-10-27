"""Assembles a Grade 9 Mathematics module (same shape as the Pre-Technical ones) from the pieces a scripts/maths/m_*.py file writes:
   NT  {topic id: [board pages]}           Watch and learn
   PR  {topic id: solve page}              Try it
   RV  {topic id: [revision sections]}     Revision notes   (use Q, P, UL, OL, TB, BOX, DIA from scripts/revision.py)
   EXAM {topic id: [(question, answer)]}   exam-style questions at the end of the revision notes
   QZ  {topic id: [quiz questions]}        Quick questions  (mcq, tf, fill from mathboard.py)
The module assessment takes the first three multiple-choice questions of every topic."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mathboard import *
from revision import Q, P, UL, OL, TB, BOX, DIA

def assemble(ID, TITLE, KIQ, OUT, GLOSS, NT, PR, RV, EXAM, QZ, ROUNDS, hero='amani'):
    topics = []
    for i, (oid, otext) in enumerate(OUT):
        tid = 't%d' % (i + 1)
        rv = {'type': 'revnotes', 'auto': True, 'v': 2, 'title': otext, 'outcome': '%s (KICD outcome %s)' % (otext, oid), 'sections': RV[tid], 'exam': [{'q': q, 'a': a} for q, a in EXAM.get(tid, [])]}
        topics.append({'id': tid, 'title': otext, 'outcome': oid, 'items': [
            {'id': 'nt', 'type': 'lesson', 'title': 'Watch and learn', 'pages': NT[tid]}, {'id': 'pr', 'type': 'lesson', 'title': 'Try it', 'pages': [PR[tid]]},
            {'id': 'rv', 'type': 'lesson', 'title': 'Revision notes', 'pages': [rv]},
            {'id': tid + 'q', 'type': 'quiz', 'title': 'Quick questions', 'intro': 'Let us check what you learned in this topic. Try the %d questions that follow.' % len(QZ[tid]), 'questions': QZ[tid]}]})
    A = [dict(q) for tid in QZ for q in QZ[tid][:6] if 'options' in q][:0]
    for tid in QZ:
        n = 0
        for q in QZ[tid]:
            if 'options' in q and n < 3: A.append(dict(q)); n += 1
    return {'id': 'g9-math-' + ID, 'title': TITLE, 'hero': hero, 'draft': True, 'kiq': KIQ, 'outcomes': [{'id': a, 'text': b, 'topic': b} for a, b in OUT], 'glossary': [{'term': a, 'def': b} for a, b in GLOSS], 'topics': topics,
            'game': {'rounds': [{'clue': c, 'answer': a} for c, a in ROUNDS]}, 'assessment': {'intro': 'Answer all the questions. You will see your results at the end.', 'questions': A}}
