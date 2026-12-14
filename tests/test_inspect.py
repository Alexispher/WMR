import unittest, tempfile, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
SCRIPT=Path(__file__).resolve().parents[1]/'scripts'/'inspect_ring.py'
class TestInspect(unittest.TestCase):
 def test_views_and_mark(self):
  with tempfile.TemporaryDirectory() as t:
   t=Path(t); p=t/'input.png'; im=Image.new('RGB',(128,96),'gray')
   ImageDraw.Draw(im).ellipse((50,30,70,46),outline='white',width=2)
   im.save(p); before=p.read_bytes()
   subprocess.run([sys.executable,str(SCRIPT),str(p),str(t/'views')],check=True)
   self.assertEqual(len(list((t/'views').glob('tile_*.png'))),48)
   self.assertTrue((t/'views'/'dark_detail_7.png').exists())
   self.assertTrue((t/'views'/'hue.png').exists())
   subprocess.run([sys.executable,str(SCRIPT),str(p),str(t/'mark'),'--mark','60','38','16'],check=True)
   with Image.open(t/'mark'/'marked.png') as marked:
    self.assertEqual(marked.size,im.size)
    self.assertEqual(marked.getpixel((60,22)),(200,50,255))
   self.assertEqual(p.read_bytes(),before)
if __name__=='__main__': unittest.main()
