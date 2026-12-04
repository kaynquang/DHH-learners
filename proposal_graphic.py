from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).parent / 'proposal_assets'
OUT.mkdir(exist_ok=True)
fig, ax = plt.subplots(figsize=(15, 11))
fig.patch.set_facecolor('#ffffff')
ax.set(xlim=(0, 15), ylim=(0, 11))
ax.axis('off')
INK, MUTED, BLUE, TEAL = '#172b45', '#536378', '#225b9c', '#16736b'
def txt(x, y, s, size=12, color=INK, weight='normal', **kw):
    ax.text(x,y,s,fontsize=size,color=color,fontweight=weight,va='top',fontfamily='DejaVu Sans',**kw)
def box(x,y,w,h,title,body,face='#f3f6fa',edge='#d6dfe9',dash=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.10',facecolor=face,edgecolor=edge,linewidth=1.3,linestyle='--' if dash else '-'))
    txt(x+.18,y+h-.18,title,13,weight='bold')
    txt(x+.18,y+h-.53,body,11.1,linespacing=1.5)
def arrow(x,y,x2,y2):
    ax.annotate('',(x2,y2),(x,y),arrowprops=dict(arrowstyle='->',color=BLUE,lw=1.6))

txt(.45,10.65,'SeeSound | From Seeing to Doing',25,weight='bold')
txt(.45,10.12,'Visual tutorials that turn demonstrations into independent consonant practice',14,MUTED)
txt(.45,9.62,'01  CURRENT PROGRESS',12,TEAL,'bold')
box(.45,7.85,8.9,1.4,'Implemented: eight English consonants','/s/   /ʃ/   /f/   /p/   /b/   /m/   /n/   /tʃ/\nLearner tutorials + researcher–teacher interface; guidance varies by sound.',face='#edf7f4',edge='#82b5ab')
box(9.65,7.85,4.9,1.4,'Planned dissemination','Presentation at ECEI, Malaysia\nPlanned; acceptance not confirmed.',face='#edf7f4',edge='#82b5ab')
txt(.45,7.55,'02  PROPOSED TUTORIAL ARCHITECTURE',12,BLUE,'bold')
steps=[('Understand','See the target\nand its purpose'),('Prepare','Identify the\nrelevant movement'),('Practise parts','Rehearse and revisit\na difficult step'),('Connect','Join the movements\ninto a production'),('Try independently','Reduce prompts;\nattempt without cues')]
for i,(title,body) in enumerate(steps):
    x=.45+i*2.87
    box(x,5.74,2.57,1.38,title,body,dash=True)
    if i<4: arrow(x+2.61,6.42,x+2.82,6.42)
txt(.6,5.42,'Support when needed: illustrations • lip cues • acoustic cues • educator guidance',12,MUTED)
txt(.6,5.08,'Proposed cycle: interpret feedback → choose what to change → revisit the relevant step',12,BLUE)
txt(.45,4.58,'03  EXPAND COVERAGE & TEST LEARNING',12,BLUE,'bold')
box(.45,2.10,6.8,2.08,'Breadth: toward the English consonant inventory','Extend by sound family: fricatives, stops, nasals,\naffricates and approximants.\nAdapt tutorials to visibility, airflow, voicing and timing.\nTrack implementation and validation separately.',dash=True)
box(7.65,2.10,6.9,2.08,'Evidence: what can learners do with the tutorial?','Understand the instruction → make a purposeful revision\nProduce independently → retain learning after a delay\nTransfer to untrained words / related consonants\nUse independent ratings, not app stars as ground truth.',dash=True)
txt(.45,1.72,'RESEARCH FOCUS',11,TEAL,'bold')
txt(.45,1.36,'How do scalable visual tutorials help DHH learners understand, act and learn independently?',15,weight='bold')
txt(.45,.82,'Solid green = current implementation / reported plans. Dashed = proposed research and development.',10,MUTED)
txt(.45,.51,'Eight lessons implemented does not mean eight lessons educationally validated. DHH learner evaluation is pending.',10,MUTED)
txt(.45,.20,'Research proposal • 3 November 2026',9,MUTED)
fig.subplots_adjust(left=0,right=1,top=1,bottom=0)
for ext in ('png','svg','pdf'):
    fig.savefig(OUT / f'SeeSound_Proposal_Overview.{ext}',dpi=180,facecolor='white')
plt.close(fig)
