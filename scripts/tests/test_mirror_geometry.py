"""Check the operations actually emitted by the mirror drawing generator."""
import sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import mirrors
from carddia import F,W,H

class Pen:
 def polygon(self,*args,**kwargs):pass
class Canvas:
 instances=[]
 def __init__(self):self.d=Pen();self.im=self;self.texts=[];self.dashes=[];self.lines=[];self.instances.append(self)
 def title(self,*args):pass
 def arc(self,*args):pass
 def dot(self,*args):pass
 def line(self,*args):self.lines.append(args)
 def dash(self,*args):self.dashes.append(args)
 def text(self,xy,t,size=40,colour=None,anchor='mm'):self.texts.append((xy,t,size,anchor))

def draw(kind,ratio):
 with patch.object(mirrors,'Cv',Canvas):return mirrors.mirror_image(kind,ratio)

class MirrorGeometryTests(unittest.TestCase):
 def test_convex_reflected_extension_is_horizontal_and_reaches_virtual_image(self):
  ratio=2;canvas=draw('convex',ratio);second=canvas.dashes[1];a,b=second[:2]
  self.assertAlmostEqual(a[1],b[1])
  expected_y=360-80/(ratio+1);expected_x=620+ratio*120/(ratio+1)
  self.assertAlmostEqual(a[1],expected_y);self.assertLess(a[0],expected_x);self.assertGreater(b[0],expected_x)
  image=next(xy for xy,t,_,_ in canvas.texts if t=='image')
  self.assertAlmostEqual(image[0],expected_x);self.assertAlmostEqual(image[1]+38,expected_y)

 def test_focal_case_has_consistent_infinity_label(self):
  canvas=draw('concave',1);texts=' '.join(t for _,t,_,_ in canvas.texts)
  self.assertIn('Image at infinity',texts);self.assertNotIn('no image forms',texts.lower())

 def test_all_existing_ratio_diagrams_keep_their_text_inside_the_canvas(self):
  for kind,ratio in [('concave',v) for v in [.25,.5,.67,1,1.5,2,3]]+[('convex',2)]:
   for (x,y),text,size,anchor in draw(kind,ratio).texts:
    left,top,right,bottom=F(size).getbbox(text,anchor=anchor)
    with self.subTest(kind=kind,ratio=ratio,text=text):
     self.assertGreaterEqual(x+left,0);self.assertLessEqual(x+right,W)
     self.assertGreaterEqual(y+top,0);self.assertLessEqual(y+bottom,H)

 def test_magnified_virtual_image_keeps_correct_height_ratio_after_fitting(self):
  ratio=.67;canvas=draw('concave',ratio)
  object_label=next(xy for xy,t,_,_ in canvas.texts if t=='object')
  image_label=next(xy for xy,t,_,_ in canvas.texts if t=='image')
  object_height=360-(object_label[1]+40);image_height=360-(image_label[1]+38)
  self.assertAlmostEqual(image_height/object_height,1/(1-ratio))
if __name__=='__main__':unittest.main()
