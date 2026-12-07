"""Arial metrics for the line-drawing compiler; JSON in, JSON out."""
import json,sys
from PIL import ImageFont
sys.stdin.reconfigure(encoding='utf-8');sys.stdout.reconfigure(encoding='utf-8')
requests=json.load(sys.stdin);fonts={};result={}
for text,size,bold in requests:
 key=(size,bold)
 if key not in fonts:fonts[key]=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf'if bold else'C:/Windows/Fonts/arial.ttf',size)
 font=fonts[key];box=font.getbbox(text,anchor='ls')
 result[json.dumps([text,size,bold],ensure_ascii=False,separators=(',',':'))]=[float(font.getlength(text)),box[1],box[3]]
json.dump(result,sys.stdout,ensure_ascii=False,separators=(',',':'))
