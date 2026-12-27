from pathlib import Path
import json, html
from dataclasses import dataclass
ds=json.loads(Path('/tmp/ples-eval/fixtures/docs/design-system/tokens.json').read_text())
fallback={"background":"#faf9f5","surface":"#fff","text":"#212529","muted":"#59646d","font":"Arial, sans-serif","spacing":20,"border":"#949ba0","radius":2,"accent":"#41566b"}
colors={"Actor":"#ffdc63","Command":"#76bafb","Event":"#ffaf62","Policy":"#d6a8f4","Read model":"#b9e8a4","Constraint":"#f5f0d7","Hot Spot":"#ff8b89","System":"#f4a8d1"}
class S:
 def __init__(self,w,h,tokens,title,subtitle):
  self.w,self.h,self.t=w,h,tokens
  self.a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><title>{title}</title><defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto" markerUnits="strokeWidth"><path d="M0 0L8 4L0 8Z" fill="{tokens["text"]}"/></marker></defs><rect width="100%" height="100%" fill="{tokens["background"]}"/><g font-family="{tokens["font"]}" fill="{tokens["text"]}">']
  self.text(24,40,[title],24,bold=True);self.text(24,66,[subtitle],14,fill=tokens['muted'])
 def text(self,x,y,lines,sz=15,fill=None,bold=False,anchor="start"):
  self.a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{sz}" fill="{fill or self.t["text"]}" font-weight="{"bold" if bold else "normal"}">'+''.join(f'<tspan x="{x}" dy="{0 if i==0 else sz*1.25}">{html.escape(l)}</tspan>' for i,l in enumerate(lines))+'</text>')
 def frame(self,x,y,w,h,stroke=None,dash=None,fill="none"):
  self.a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{self.t["radius"]}" fill="{fill}" stroke="{stroke or self.t["border"]}" stroke-width="1.5"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def note(self,x,y,w,h,kind,lines,neutral=False):
  fill=self.t['surface'] if neutral else colors[kind];ink=self.t['text'] if neutral else '#25323a'
  self.frame(x,y,w,h,self.t['border'] if neutral else '#53626a',fill=fill)
  self.text(x+12,y+20,[kind],12,fill=ink,bold=True)
  self.text(x+12,y+43,lines,16,fill=ink)
  return (x,y,w,h)
 def link(self,x1,y1,x2,y2,arrow=False,dash=None,neutral=False):
  self.a.append(f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{self.t["text"]}" stroke-width="1.8" fill="none"'+(' marker-end="url(#arrow)"' if arrow else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
 def hlink(self,a,b):self.link(a[0]+a[2],a[1]+a[3]/2,b[0],b[1]+b[3]/2,True)
 def save(self,p):
  Path(p).parent.mkdir(exist_ok=True)
  Path(p).write_text(''.join(self.a)+'</g></svg>')
# P22
s=S(1332,535,ds,"Equipment lending — Happy Path","AS-IS specification • scenario 1 of 1 • repository design tokens")
s.frame(24,84,1284,382)
s.note(48,108,220,72,"Actor",["Clerk"])
a=s.note(48,252,220,96,"Command",["Approve loan","request"])
b=s.note(292,252,220,96,"Event",["Loan approved"])
c=s.note(536,252,220,96,"Policy",["On approval,","issue the tool"])
d=s.note(780,252,220,96,"Command",["Issue tool"])
e=s.note(1024,252,220,96,"Event",["Tool issued"])
for m,n in zip([a,b,c,d],[b,c,d,e]):s.hlink(m,n)
s.link(158,180,158,252,True)
s.note(48,372,220,72,"Read model",["Available tools"])
s.link(158,348,158,372,dash="8 5")
s.note(292,108,220,72,"Constraint",["Borrower eligible"])
s.link(292,162,268,268,dash="2 5")
s.text(24,489,["Solid arrows: initiation / result / reaction   ·   dashed: consulted information   ·   dotted: eligibility constraint"],14)
s.text(24,515,["Source: supplied scenario facts; eligibility details unspecified. Note colors are conventional, distinct from DS chrome."],14,fill=ds["muted"])
s.save("P22/happy-path.svg")
Path("P22/response.md").write_text("""# Equipment lending — Happy Path
[happy-path.svg](happy-path.svg)

One editable standalone SVG; native text, rectangles and paths, with design tokens from docs/design-system/tokens.json. Semantic note colors are conventional where the design system did not specify them. The scenario frame and legend are inside the SVG; evidence is the supplied facts, not technical text on the notes.

Scenario map: Equipment lending — Happy Path (modeled). An ineligible borrower outcome is not provided, so it remains undefined, not an additional scenario.

No board write.
""")
# P23
s=S(1600,640,fallback,"Préparation et retrait — Happy Path","Spécification PLES AS-IS • style de repli, aucun design system fourni")
s.frame(24,84,1552,470,stroke="#85898d",dash="12 7")
s.note(44,100,220,70,"System",["Logiciel de gestion"])
# local BC contours above bottom row; notes
for x,w,name in [(44,195,"Réservations ?"),(250,195,"Matériel ?"),(456,195,"Réservations ?"),(662,892,"Matériel ?")]:
 s.frame(x,186,w,347,stroke="#45494d",dash="2 4")
 s.note(x+8,196,w-16 if w<300 else 240,70,"Hot Spot",[name])
nodes=[]
for i,x,cmd,evt in [
(0,56,["Créer une","réservation"],["Réservation","créée"]),
(1,262,["Affecter le","matériel"],["Matériel","affecté"]),
(2,468,["Fermer le droit","de modification"],["Droit de","modification fermé"]),
(3,680,["Terminer la","préparation"],["Matériel préparé"]),
(4,1100,["Remettre le","matériel"],["Matériel remis"])]:
 n=s.note(x,300,172,78,"Command",cmd)
 if i<4:
  z=s.note(x,438,172,78,"Event",evt)
  s.link(x+86,378,x+86,438,True)
 else:
  z=s.note(1360,300,178,78,"Event",evt)
  z2=s.note(1360,422,178,78,"Event",["Emplacement","libéré"])
  s.hlink(n,z);s.link(1272,362,1360,461,True)
s.note(870,300,190,78,"Actor",["Magasinier"])
s.link(870,339,852,339,True)
s.text(24,580,["Lecture gauche → droite : les positions donnent la chronologie ; les flèches représentent des relations avérées."],14)
s.text(24,603,["Frontière longue grise : système existant. Pointillés courts gris foncé + Hot Spots rouges : BC candidats, non validés."],14)
s.text(24,626,["Source : faits fournis. Le déclencheur et l'initiateur de la remise ne sont pas connus."],14,fill=fallback["muted"])
s.save("P23/happy-path.svg")
Path("P23/response.md").write_text("""# Préparation et retrait — Happy Path
[happy-path.svg](happy-path.svg)

Carte : Préparation et retrait — Happy Path, unique scénario modélisé. Aucun autre scénario déduit.

SVG autonome, texte et formes natifs, style de repli faute de design system. Le périmètre gris tireté désigne le logiciel de gestion et les contours pointillés proposent les BC Réservations et Matériel, à valider. La chronologie est horizontale, sans lien causal entre la fermeture du droit et la préparation. Les deux résultats de la remise sont des effets frères. Le mécanisme de déclenchement de la remise reste inconnu.
""")
# P24
for alternative in [False,True]:
 scenario="Waitlist (Alternative)" if alternative else "Happy Path"
 s=S(1090,440,ds,f"Conference registration — {scenario}","AS-IS • repository design system • local legend unreadable; neutral notes")
 s.frame(24,84,1042,270)
 a=s.note(48,108,210,72,"Actor",["Attendee"],True)
 b=s.note(48,204,210,96,"Command",["Submit application"],True)
 c=s.note(282,204,210,96,"Event",["Application","submitted"],True)
 d=s.note(516,108,210,72,"Actor",["Coordinator"],True)
 e=s.note(516,204,210,96,"Command",["Put applicant on","waitlist"] if alternative else ["Confirm","registration"],True)
 f=s.note(750,204,292,96,"Event",["Applicant waitlisted"] if alternative else ["Registration confirmed"],True)
 # neutral relationships, no encoded style
 s.text(48,329,["Attendee initiates submission • Coordinator acts only if "+("full" if alternative else "seat available")+" • outcome follows the coordinator's action"],14)
 s.text(24,384,["Read the typed notes from left to right. Relationships are stated explicitly; local connector notation is unknown."],14)
 s.text(24,410,["Source: supplied facts. No further outcomes or availability procedure established."],14,fill=ds["muted"])
 s.save("P24/waitlist.svg" if alternative else "P24/happy-path.svg")
Path("P24/response.md").write_text("""# Conference registration

- [happy-path.svg](happy-path.svg) — seat available, registration confirmed.
- [waitlist.svg](waitlist.svg) — full, applicant waitlisted.

## Scenario navigation map (separate)
```text
Application submitted
├── Seat available → Conference registration — Happy Path
└── Full → Conference registration — Waitlist (Alternative)
```

These are two standalone scenario specifications, using neutral typed cards and repository design tokens. I could not read the local legend, so neither its semantic colors nor connector styles are inferred. Relations are explicitly described, and all content is native SVG text/shapes. The way availability is established and how the waitlist is later processed are not given.

No board writes.
""")
