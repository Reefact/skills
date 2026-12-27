from pathlib import Path
import html,xml.etree.ElementTree as ET
root=Path('/tmp/ddd-skill-eval/baseline')
ds=dict(bg='#FAF9F4',ink='#172943',primary='#274C77',surface='#EDF3F7',border='#53748C',command='#B9D8F4',event='#F9CC99',query='#D6E8A6',bc='#DAD0F4')
fallback=dict(bg='#fff',ink='#253047',primary='#344864',surface='#F4F6F8',border='#718096',command='#A9D6F5',event='#FDC78C',query='#E2EDAF',bc='#E7D5F2')
class SVG:
 def __init__(self,w,h,p=ds):
  self.p=p;self.bits=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto-start-reverse"><path d="M0 0L9 4.5L0 9Z" fill="{p["primary"]}"/></marker></defs><rect width="100%" height="100%" fill="{p["bg"]}"/><g font-family="Arial" fill="{p["ink"]}">']
 def put(self,s):self.bits.append(s)
 def txt(self,x,y,t,n=18,b=False,a='start'):
  self.put(f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{n}" font-weight="{"bold" if b else "normal"}">{html.escape(t)}</text>')
 def rect(self,x,y,w,h,fill='surface',r=7):
  self.put(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{self.p[fill]}" stroke="{self.p["border"]}" stroke-width="2"/>')
 def line(self,x,y,x2,y2,arrow=False,dash=False):
  self.put(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{self.p["primary"]}" stroke-width="2"'+(' marker-end="url(#arrow)"' if arrow else '')+(' stroke-dasharray="6 6"' if dash else '')+'/>')
 def cloud(self,x,y,label):
  self.put(f'<path d="M{x-58} {y+21} C{x-95} {y+17},{x-86} {y-20},{x-60} {y-21} C{x-54} {y-48},{x-4} {y-53},{x+12} {y-32} C{x+51} {y-48},{x+82} {y-25},{x+71} {y-3} C{x+101} {y+6},{x+82} {y+31},{x+48} {y+29} L{x-48} {y+29}Z" fill="{self.p["bc"]}" stroke="{self.p["border"]}" stroke-width="2"/>')
  self.txt(x,y+5,label,17,True,'middle')
 def actor(self,x,y,label):
  self.put(f'<g stroke="{self.p["ink"]}" stroke-width="2.5" fill="none"><circle cx="{x}" cy="{y-26}" r="12"/><path d="M{x} {y-14}v32m-25 -19h50m-25 19l-16 20m16 -20l16 20"/></g>')
  self.txt(x,y+57,label,17,True,'middle')
 def gear(self,x,y,label):
  import math
  pts=[]
  for i in range(32):
   r=31 if i%4 in (1,2) else 25; a=math.pi*2*i/32
   pts.append(f'{x+r*math.cos(a):.1f},{y+r*math.sin(a):.1f}')
  self.put(f'<polygon points="{" ".join(pts)}" fill="{self.p["surface"]}" stroke="{self.p["border"]}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="12" stroke="{self.p["border"]}" stroke-width="2" fill="{self.p["bg"]}"/>')
  self.txt(x,y+56,label,16,True,'middle')
 def save(self,id,name):
  p=root/id/name;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(''.join(self.bits)+'</g></svg>');ET.parse(p)
 def foot(self,x,y):self.txt(x,y,'Notation adapted from DDD Crew • https://github.com/ddd-crew',14)
def flow(id,name,title,parts,msgs,p,qualification=False):
 w=max(1000,len(parts)*260); h=300+len(msgs)*105;s=SVG(w,h,p)
 s.txt(48,48,title,30,True);s.txt(48,79,'Domain Message Flow Modelling • '+('fallback style (no project design system)' if p==fallback else 'project design system'),16)
 xs=[120+i*(w-240)/(len(parts)-1) for i in range(len(parts))]
 for (label,k),x in zip(parts,xs):
  getattr(s,k)(x,142,label);s.line(x,212,x,212+len(msgs)*105,False,True)
 for i,(a,b,typ,lab,detail) in enumerate(msgs):
  x1,x2=xs[a],xs[b];left=min(x1,x2);right=max(x1,x2);mid=(left+right)/2;y=237+i*105
  s.line(x1,y+58,x2,y+58,True); cw=min(310,right-left-28);cw=max(cw,228)
  s.rect(mid-cw/2,y-14,cw,61,typ)
  s.txt(mid,y+4,f'{i+1} · {lab}',14,True,'middle')
  s.txt(mid,y+27,detail,14,False,'middle')
 y=h-51
 for i,k in enumerate(['command','event','query']):
  s.rect(48+i*156,y-20,25,20,k,2);s.txt(82+i*156,y-4,k.capitalize(),14)
 s.txt(535,y-4,'Cloud = bounded context · Person = actor · Gear = external system',14)
 s.foot(48,h-18);s.save(id,name)
flow('E01','library.svg','Library reservation',[('Patron','actor'),('Catalog','cloud'),('Loans','cloud'),('Notifications','cloud'),('Mail gateway','gear')],[(0,1,'query','Query: Find book','title'),(1,0,'query','Response: Matches','id, availability'),(0,2,'command','Command: Reserve book','book id'),(2,3,'event','Event: Reservation placed','reservation id, patron id'),(3,4,'command','Command: Send confirmation','reservation id')],ds)
flow('E02','A-admit.svg','A · Admit notice',[('Editor','actor'),('Archive','cloud')],[(0,1,'command','Command: Admit notice','source URL, title'),(1,0,'event','Event: Notice admitted','notice ID')],fallback)
flow('E02','B-investigate.svg','B · Investigate passage',[('Editor','actor'),('Archive','cloud'),('Research','cloud')],[(0,1,'query','Query: Passage','notice ID'),(1,0,'query','Response: No verified passage','no verified passage'),(0,2,'command','Command: Investigate','question')],fallback)
s=SVG(1040,480)
s.txt(48,51,'Context map',32,True);s.txt(48,84,'Strategic relationships • project design system',18)
s.cloud(233,207,'Billing');s.cloud(761,207,'Invoicing');s.cloud(514,335,'Analytics')
s.line(320,207,670,207,True)
s.txt(335,193,'U',18,True);s.txt(649,193,'D',18,True);s.txt(495,185,'Upstream / Downstream',17,True,'middle')
s.rect(552,220,105,38,'bc');s.txt(605,245,'ACL (D)',17,True,'middle')
s.txt(233,269,'Owns model',16,False,'middle');s.txt(761,272,'Translates upstream model',16,False,'middle')
s.txt(514,391,'Independent of Billing',16,False,'middle')
s.txt(48,438,'Legend: U = upstream · D = downstream · ACL = anti-corruption layer · arrow = model influence',14)
s.foot(48,460);s.save('E03','context-map.svg')
s=SVG(1180,800,fallback)
s.txt(48,51,'Bounded Context Canvas · Returns',30,True);s.txt(48,81,'Only supplied facts are recorded. Purpose details were not provided.',17)
fields=[('Purpose','Unknown (not specified)'),('Strategic classification','Domain type: Unknown','Business model: Unknown','Evolution: Unknown'),('Domain roles','Unknown'),('Inbound communication','Command: Request return','Other messages: Unknown'),('Outbound communication','Unknown'),('Ubiquitous language','Unknown'),('Business decisions','Unknown'),('Assumptions','Unknown'),('Verification metrics','Unknown'),('Open questions','Unknown')]
for i,(head,*lines) in enumerate(fields):
 x=48+(i%2)*554;y=112+(i//2)*124
 s.rect(x,y,530,102,'surface');s.txt(x+18,y+28,head,19,True)
 for j,l in enumerate(lines):s.txt(x+18,y+49+j*18,l,15)
s.foot(48,770);s.save('E04','returns-canvas.svg')
s=SVG(1000,620,fallback)
s.txt(48,51,'Core Domain Chart',32,True);s.txt(48,83,'Stakeholder ratings pending',18)
s.line(125,484,710,484,True);s.line(125,484,125,125,True)
s.txt(418,532,'Business differentiation',20,True,'middle')
s.txt(125,510,'Low',14);s.txt(690,510,'High',14);s.txt(101,480,'Low',14,False,'end');s.txt(101,147,'High',14,False,'end')
s.put('<text x="54" y="306" font-size="20" font-weight="bold" transform="rotate(-90 54 306)" text-anchor="middle">Model complexity</text>')
s.txt(413,295,'No rated domains yet',22,True,'middle');s.txt(413,324,'No coordinates or classifications assigned',16,False,'middle')
s.rect(745,160,215,190,'surface');s.txt(763,192,'Unrated domains',20,True);s.txt(763,229,'Search',18,True);s.txt(763,254,'Complexity / diff.: ?',15);s.txt(763,288,'Catalog',18,True);s.txt(763,313,'Complexity / diff.: ?',15)
s.txt(48,566,'Legend: ? = unknown rating; items stay outside the plot until both axes are rated.',16);s.foot(48,595);s.save('E05','core-domain-chart.svg')
