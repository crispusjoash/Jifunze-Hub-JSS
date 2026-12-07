import unittest,json
from mathboard import B,TBL,head
from teaching_structures import structures,revision_block
from mathmod import point_steps

class TeachingContracts(unittest.TestCase):
 def test_original_rows_survive_drawing_cards_and_revision(self):
  rows=[['Element','Symbol','Z','A'],['Hydrogen','H','1','1'],['Neon','Ne','10','20']]
  beat=B('The table gives particle counts.',head('Elements'),TBL(rows,100,150,220,50),clear=True)
  for op in beat['ops']:
   if op.get('o')=='w'and op.get('y',0)>105:op['t']='drawing-only label'
  data=structures(json.loads(json.dumps(beat)))[0]
  self.assertEqual(data['rows'],rows[1:]);self.assertEqual(data['cols'],rows[0])
  cards=point_steps(beat,'Atomic structure',[])
  self.assertTrue(cards);self.assertEqual(cards[0]['teaching'][0]['rows'],rows[1:])
  self.assertEqual(revision_block(data)['rows'],rows[1:])
 def test_headerless_data_does_not_drop_first_row(self):
  rows=[['5','5'],['6','5'],['7','7'],['8','3']]
  beat=B('Frequency data',head('Frequencies'),TBL(rows,100,150,200,50,head=False))
  self.assertEqual(structures(beat)[0]['cols'],[])
  self.assertEqual(structures(beat)[0]['rows'],rows)
 def test_multiple_tables_are_not_cut_to_one(self):
  beat=B('Compare the tables.',head('Two tables'),TBL([['A','B'],['1','2']],50,150,200,50),TBL([['C','D'],['3','4']],700,150,200,50))
  self.assertEqual(len(structures(beat)),2)
  self.assertEqual(len(point_steps(beat,'Compare',[])[0]['teaching']),2)
 def test_sparse_coordinate_grid_is_not_a_data_table(self):
  ops=[dict(o='ln',a=[x,150],b=[x,250],c='white')for x in [100,200,300]]+[dict(o='ln',a=[100,y],b=[300,y],c='white')for y in [150,200,250]]+[dict(o='w',t='P',x=150,y=180,s=24,c='white')]
  self.assertEqual(structures(dict(say='A coordinate grid',ops=ops))[0]['kind'],'boardfig')
 def test_legacy_table_keeps_intentional_blank_cells(self):
  rows=[['Left','Baseline','Right'],['','20',''],['15','40',''],['','60','10']]
  beat=B('A field book',head('Field book'),TBL(rows,100,150,200,50));beat.pop('teaching')
  for op in beat['ops']:op.pop('tableData',None)
  self.assertEqual(structures(beat)[0]['rows'],rows[1:])

if __name__=='__main__':unittest.main()
