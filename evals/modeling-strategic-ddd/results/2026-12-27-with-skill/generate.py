from pathlib import Path
from xml.sax.saxutils import escape
import math
BASE=Path(__file__).parent
DS=dict(bg="#FAF9F4",ink="#172943",primary="#274C77",surf="#EDF3F7",border="#53748C",command="#B9D8F4",event="#F9CC99",query="#D6E8A6",context="#DAD0F4",font="Arial")
FB=dict(bg="#FFFFFF",ink="#182438",primary="#334155",surf="#F1F5F9",border="#334155",command="#CFE8FF",event="#FFE0A6",query="#DDF1AA",context="#E4D6F8",font="system-ui, sans-serif")
refs={"domain-message-flow":("Domain Message Flow Modelling","domain-message-flow-modelling","59af1fa175967f266bcb0ecfc0d36c31e6e5e0d6"),"context-map":("Context Mapping","context-mapping","6362f2793fd57e8d6e0dc78ed1dbf797ce5aa6c8"),"bounded-context-canvas":("Bounded Context Canvas V5","bounded-context-canvas","4fa482d6521d9f4e4a0e26a639d52d01754cb07a"),"core-domain-chart":("Core Domain Charts","core-domain-charts","753e0a83a148d91d0f01b24dc3a2f7004aa58bd9")}
def attrs(**kw): return ''.join(f' {k.replace("_","-")}="{escape(str(v))}"' for k,v in kw.items())
class SVG:
 def __init__(self,w,h,title,diagram,subtitle,ds=FB,scenario=None):
  self.w,self.h,self.ds,self.p=w,h,ds,[]
  self.method,self.repo,self.rev=refs[diagram]
  self.style='docs/design-system/README.md' if ds==DS else 'fallback'
  self.add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title description" data-diagram="{diagram}" data-ds="{self.style}"'+(f' data-scenario="{escape(scenario)}"' if scenario else '')+'>')
  self.add(f'<title id="title">{escape(title)}</title><desc id="description">{escape(subtitle)}</desc><metadata>Method: DDD Crew · https://github.com/ddd-crew/{self.repo}/tree/{self.rev} · Original diagram; design system: {self.style}; palette and typography resolved locally.</metadata>')
  self.add(f'<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="strokeWidth"><path d="M0 0L8 4 0 8Z" fill="{ds["ink"]}"/></marker><style>text {{ font-family:{ds["font"]}; fill:{ds["ink"]}; }} </style></defs>')
  self.rect(0,0,w,h,ds['bg'],stroke="none",rx=0)
  self.txt(32,45,title,32,bold=True); self.txt(32,74,subtitle,16)
 def add(self,s): self.p.append(s)
 def group(self,**kw):self.add('<g'+attrs(**kw)+'>')
 def end(self):self.add('</g>')
 def txt(self,x,y,s,size=17,bold=False,anchor="start"):
  self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}"'+(' font-weight="700"' if bold else '')+'>'+escape(s)+'</text>')
 def rect(self,x,y,w,h,fill,stroke=None,rx=8): self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke or self.ds["border"]}" stroke-width="2"/>')
 def circle(self,x,y,r,fill,stroke=None):self.add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke or self.ds["border"]}" stroke-width="2"/>')
 def path(self,d,fill="none",dash=None,arrow=False,stroke=None,**kw):
  self.add(f'<path d="{d}" fill="{fill}" stroke="{stroke or self.ds["border"]}" stroke-width="2"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' marker-end="url(#arrow)"' if arrow else '')+attrs(**kw)+'/>')
 def party(self,x,y,id,name,kind):
  self.group(data_role="participant",data_id=id,data_kind=kind,transform=f'translate({x} {y})')
  if kind=="actor":
   self.circle(0,-29,13,self.ds['ink'],self.ds['ink'])
   self.path("M-12 -10Q0 -20 12 -10L19 17H10L8 40H-8L-10 17H-19Z",self.ds['ink'],stroke=self.ds['ink'])
   self.txt(0,64,name,17,True,"middle")
  elif kind=="context":
   self.path("M-74 12 C-86 -4 -68 -27 -50 -25 C-40 -48 -9 -49 5 -33 C28 -48 60 -34 59 -15 C88 -8 91 19 70 30 Q62 37 44 37H-50 C-72 37 -84 26 -74 12Z",self.ds['context'])
   self.txt(0,6,name,17,True,"middle")
  else:
   coords=[]
   for i in range(32):
    a=2*math.pi*i/32
    r=37 if i%4 in (0,3) else 47
    coords.append((r*math.cos(a),r*math.sin(a)))
   self.path('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in coords)+'Z',self.ds['surf'])
   self.circle(0,0,17,self.ds['bg']);self.txt(0,70,name,17,True,"middle")
  self.end()
 def connector(self,num,frm,to,d):self.path(d,dash="8 6",arrow=True,stroke=self.ds['ink'],data_role="connector",data_order=num,data_from=frm,data_to=to)
 def card(self,x,y,w,h,num,kind,frm,to,name,content):
  self.group(data_role="message",data_order=num,data_kind=kind,data_from=frm,data_to=to)
  self.rect(x,y,w,h,self.ds[kind])
  self.circle(x+20,y+21,13,self.ds['bg']);self.txt(x+20,y+26,str(num),14,True,'middle')
  self.txt(x+40,y+26,kind.title(),14,True);self.txt(x+14,y+50,name,17,True)
  self.group(data_role="contents")
  if kind=="query":
   for i,(r,s) in enumerate(zip(("request","response"),content)):
    self.group(data_role=r);self.txt(x+14,y+75+i*26,r.title()+": "+s,15);self.end()
  else:
   for i,s in enumerate(content):self.txt(x+14,y+75+i*20,s,15)
  self.end();self.end()
 def legend(self,y):
  self.txt(32,y,"Legend",16,True)
  for x,k in zip([130,280,430],["command","event","query"]):
   self.rect(x,y-16,20,20,self.ds[k],rx=2); self.txt(x+27,y,k.title(),15)
  self.path(f'M565 {y-6}H625',dash="8 6",arrow=True,stroke=self.ds['ink']);self.txt(642,y,"Sender → recipient",15)
  self.txt(32,y+31,"Person = actor · Cloud = bounded context · Gear = external system · Circled number = business order",15)
 def save(self,p):
  self.path(f'M32 {self.h-47}H{self.w-32}')
  self.txt(32,self.h-23,f'Method: DDD Crew · {self.method} · Revision {self.rev[:12]} · {self.style}',13)
  self.add('</svg>')
  p=BASE/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('\n'.join(self.p))
# E01
s=SVG(1440,730,"Library · reserve a book","domain-message-flow","Patron searches Catalog, requests reservation from Loans; Notifications asks Mail gateway to send confirmation.",DS,"Book reservation")
s.party(70,390,"patron","Patron","actor");s.party(479,190,"catalog","Catalog","context");s.party(425,410,"loans","Loans","context");s.party(850,410,"notifications","Notifications","context");s.party(1270,410,"mail","Mail gateway","system")
s.connector(1,"patron","catalog","M70 347V190H401");s.card(110,205,268,117,1,"query","patron","catalog","Find book","Title|Matches: ID, availability".split("|"))
s.connector(2,"patron","loans","M84 402H344");s.card(125,455,228,92,2,"command","patron","loans","Reserve book",["Book ID"])
s.connector(3,"loans","notifications","M503 410H770");s.card(533,429,220,112,3,"event","loans","notifications","Reservation placed",["Reservation ID","Patron ID"])
s.connector(4,"notifications","mail","M929 410H1223");s.card(956,429,248,92,4,"command","notifications","mail","Send confirmation",["Reservation ID"])
s.legend(617);s.save(Path("E01/library.svg"))
# E02 A
s=SVG(850,650,"A · Admit notice","domain-message-flow","Editor requests admission; Archive reports the admitted notice.",scenario="Admit notice")
s.party(110,320,"editor","Editor","actor");s.party(735,320,"archive","Archive","context")
s.connector(1,"editor","archive","M120 306H663");s.card(264,190,322,92,1,"command","editor","archive","Admit notice",["Source URL, title"])
s.connector(2,"archive","editor","M660 336H129");s.card(264,357,322,92,2,"event","archive","editor","Notice admitted",["Notice ID"])
s.legend(522);s.save(Path("E02/admit.svg"))
# E02 B
s=SVG(850,700,"B · Investigate passage","domain-message-flow","Editor looks for a verified passage; none is returned. Editor requests investigation.",scenario="Investigate passage")
s.party(105,333,"editor","Editor","actor");s.party(690,172,"archive","Archive","context");s.party(690,405,"research","Research","context")
s.connector(1,"editor","archive","M105 290V172H609");s.card(150,185,322,117,1,"query","editor","archive","Find passage",["Notice ID","No verified passage"])
s.connector(2,"editor","research","M121 344H142V405H609");s.card(150,424,322,92,2,"command","editor","research","Investigate",["Question"])
s.legend(573);s.save(Path("E02/investigate.svg"))
# E03
s=SVG(1100,820,"Context map · Billing model","context-map","Perspective: strategic model influence and independently evolving contexts.",DS)
for x,y,n in [(220,270,"Billing"),(850,270,"Invoicing"),(220,560,"Analytics")]:
 s.group(data_role="context");s.circle(x,y,108,DS['context']);s.txt(x,y+5,n,23,True,"middle");s.end()
s.group(data_role="relationship",data_from="Billing",data_to="Invoicing",data_kind="upstream-downstream")
s.path("M328 270H742",stroke=DS['primary']);s.circle(351,270,18,DS['bg']);s.txt(351,276,"U",16,True,"middle")
s.circle(719,270,18,DS['bg']);s.txt(719,276,"D",16,True,"middle")
s.rect(670,220,71,35,DS['surf']);s.txt(705,243,"ACL",16,True,"middle")
s.txt(535,211,"Model translation",17,True,'middle');s.txt(535,304,"Planning agreement not supplied",15,False,'middle');s.end()
s.group(data_role="relationship",data_from="Billing",data_to="Analytics",data_kind="free")
s.path("M220 378V452",dash="2 7",stroke=DS['primary']);s.txt(241,423,"Free · independent",16,True);s.end()
s.txt(425,500,"Legend",18,True);s.txt(425,530,"U = upstream (controls model)",16);s.txt(425,558,"D = downstream (consumes model)",16);s.txt(425,586,"ACL = Anticorruption Layer",16);s.txt(425,614,"Solid = upstream/downstream relationship",16);s.txt(425,642,"Dotted Free = stated independence",16)
s.save(Path("E03/context-map.svg"))
# E04
s=SVG(1440,930,"Bounded Context Canvas V5 · Returns","bounded-context-canvas","One bounded context · supplied and unknown information",FB)
def sect(key,x,y,w,h,title,lines,fill=None):
 s.group(data_role="section",data_section=key);s.rect(x,y,w,h,fill or FB['surf']);s.txt(x+16,y+29,title,18,True)
 for i,line in enumerate(lines):s.txt(x+16,y+57+i*25,line,16)
 s.end()
sect("name",32,95,1376,73,"Name",["Returns"])
s.txt(1390,123,"V5 · DDD Crew",16,True,'end')
sect("purpose",32,184,440,146,"Purpose",["Not supplied"])
sect("strategic-classification",488,184,464,146,"Strategic Classification",["Domain type: Unknown","Business model effect: Unknown","Evolution: Unknown"])
sect("domain-roles",968,184,440,146,"Domain Roles",["Unknown"])
s.group(data_role="section",data_section="inbound-communication");s.rect(32,346,390,304,FB["surf"]);s.txt(48,375,"Inbound Communication",18,True);s.txt(48,403,"Collaborator: Unknown",16)
s.rect(48,436,342,80,FB['command']);s.txt(62,464,"Command",15,True);s.txt(62,493,"Request return",18,True)
s.path("M390 476H438",arrow=True,stroke=FB['ink']);s.end()
sect("ubiquitous-language",438,346,562,143,"Ubiquitous Language",["Unknown"])
sect("business-decisions",438,505,562,145,"Business Decisions",["Unknown"])
sect("outbound-communication",1016,346,392,304,"Outbound Communication",["Messages: Unknown","Collaborators: Unknown"]);s.path("M1032 456H1084",arrow=True,stroke=FB["border"]);s.txt(1096,461,"Outbound direction only",15);s.txt(1032,490,"No message supplied.",15)
sect("assumptions",32,666,440,144,"Assumptions",["Unknown"])
sect("verification-metrics",488,666,464,144,"Verification Metrics",["Unknown"])
sect("open-questions",968,666,440,144,"Open Questions",["Unknown"])
s.txt(32,847,"Blue card + Command label = known inbound command · Unknown / Not supplied = no facts available.",16)
s.save(Path("E04/returns-canvas.svg"))
# E05
s=SVG(1100,660,"Core Domain Chart","core-domain-chart","Perspective: domains supplied by stakeholders · no assessments available.")
s.group(data_role="zone",data_kind="generic");s.rect(100,135,130,350,"#E2E8F0",rx=0);s.txt(165,165,"Generic",18,True,"middle");s.end()
s.group(data_role="zone",data_kind="supporting");s.path("M230 135H410V335H715V485H230Z","#DDE8F5");s.txt(320,460,"Supporting",18,True,"middle");s.end()
s.group(data_role="zone",data_kind="core");s.path("M410 135H715V335H410Z","#D9E8C3");s.txt(562,165,"Core",18,True,"middle");s.end()
s.group(data_role="axis",data_axis="complexity");s.path("M100 485V115",arrow=True,stroke=FB["ink"]);s.group(transform="translate(40 310) rotate(-90)");s.txt(0,0,"Model Complexity",19,True,'middle');s.end();s.txt(55,142,"High",13);s.txt(58,481,"Low",13);s.end()
s.group(data_role="axis",data_axis="differentiation");s.path("M100 485H735",arrow=True,stroke=FB["ink"]);s.txt(417,530,"Business Differentiation",19,True,'middle');s.txt(100,505,"Low",13);s.txt(715,505,"High",13);s.end()
s.rect(768,135,300,350,FB['surf']);s.txt(788,167,"Pending assessment",20,True)
for i,n in enumerate(["Search","Catalog"]):
 s.group(data_role="unassessed");s.rect(790,190+i*108,254,92,FB['bg']);s.txt(803,215+i*108,n,17,True);s.txt(803,240+i*108,"Complexity: Unknown",15);s.txt(803,262+i*108,"Differentiation: Unknown",15);s.end()
s.txt(788,445,"No positions assigned.",15,True)
s.txt(100,565,"Legend: colored areas = qualitative zones. Positions and classifications are not established.",15)
s.save(Path("E05/core-domain-chart.svg"))
