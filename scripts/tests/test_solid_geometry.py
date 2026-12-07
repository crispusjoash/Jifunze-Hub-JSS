import math,sys,unittest
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import solids
from carddia import Cv,F

class Canvas(Cv):
 latest=None
 def __init__(self):
  super().__init__();Canvas.latest=self;self.polygons=[];self.labels=[]
 def poly(self,pts,*args,**kw):
  self.polygons.append(pts);return super().poly(pts,*args,**kw)
 def text(self,xy,t,sz=40,c=solids.INK,anchor='mm'):
  self.labels.append((xy,t,sz,anchor));return super().text(xy,t,sz,c,anchor)

class SolidGeometryTests(unittest.TestCase):
 def test_prism_end_faces_match_equal_rectangle_widths(self):
  with patch.object(solids,'Cv',Canvas):solids.net('prism')
  triangles=[p for p in Canvas.latest.polygons if len(p)==3]
  self.assertEqual(len(triangles),2)
  for points in triangles:
   for i in range(3):self.assertAlmostEqual(math.dist(points[i],points[(i+1)%3]),140)
 def test_net_captions_fit_canvas(self):
  for name in solids.NETTEXT:
   with patch.object(solids,'Cv',Canvas):solids.net(name)
   for xy,t,size,anchor in Canvas.latest.labels:
    if xy[1]<550:continue
    box=Canvas.latest.d.textbbox(xy,t,font=F(size),anchor=anchor)
    self.assertGreaterEqual(box[0],0,(name,t,box));self.assertLessEqual(box[2],1000,(name,t,box));self.assertLessEqual(box[3],640)
 def test_cylinder_circles_meet_curved_surface_rectangle(self):
  image=solids.net('cylinder')
  # At the two tangent points there must be no white gap between circles
  # and the rectangle, unlike the disconnected former component layout.
  for y in range(248,263):self.assertNotEqual(image.getpixel((330,y)),(255,255,255))
  for y in range(378,393):self.assertNotEqual(image.getpixel((330,y)),(255,255,255))

if __name__=='__main__':unittest.main()
