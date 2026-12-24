"""Regenerate the original conceptual portfolio diagram (requires matplotlib)."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

fig, ax = plt.subplots(figsize=(14,8), dpi=160)
fig.patch.set_facecolor('#F4F8FC')
ax.set(xlim=(0,14), ylim=(0,8))
ax.axis('off')
ax.text(.55,7.52,'CyberArk PAM',fontsize=28,fontweight='bold',color='#16384C',va='center')
ax.text(.6,7.12,'LOGICAL REFERENCE ARCHITECTURE',fontsize=12,fontweight='bold',color='#2F7383',va='center')
ax.text(13.4,7.5,'Personal lab blueprint',fontsize=10,color='#4C6474',ha='right')

def box(x,y,w,h,title,subtitle,fill='#FFFFFF',border='#B4C8D6',fg='#153B50'):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.04,rounding_size=.12',
        linewidth=1.6,edgecolor=border,facecolor=fill,zorder=3))
    ax.text(x+w/2,y+h*.64,title,ha='center',va='center',color=fg,fontsize=13,fontweight='bold',zorder=4)
    ax.text(x+w/2,y+h*.29,subtitle,ha='center',va='center',color=fg,fontsize=10,zorder=4)

def arrow(a,b,color='#597D95',ls='-',zorder=2):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=14,color=color,linewidth=1.6,
        linestyle=ls,shrinkA=0,shrinkB=0,zorder=zorder))

def note(x,y,t):
    ax.text(x,y,t,fontsize=9,color='#4A6578',ha='center',va='center',zorder=5,
        bbox=dict(facecolor='#F4F8FC',edgecolor='none',pad=1.4))

# Top row: identities and authorized targets.
box(.55,5.73,3.0,.92,'Users & directory','Authorized identities')
box(4.38,5.73,5.25,.92,'Authorized lab targets','Windows  •  Linux  •  Database',fill='#EDF4F8')
box(10.42,5.73,3.03,.92,'Applications','Authorized retrieval')
# Service layer.
ax.add_patch(FancyBboxPatch((.35,3.85),13.3,1.29,boxstyle='round,pad=0.04,rounding_size=.15',
    linewidth=1,edgecolor='#C7D8E3',facecolor='#E5EFF6',zorder=0))
box(.55,4.03,2.9,.92,'PVWA','Access & administration')
box(3.87,4.03,2.9,.92,'PSM','Privileged sessions')
box(7.19,4.03,2.9,.92,'CPM','Credential management')
box(10.51,4.03,2.9,.92,'CP / CCP','Application retrieval')
arrow((2.0,5.73),(2.0,4.95)); note(2.42,5.34,'access')
arrow((5.32,4.95),(5.32,5.73)); note(5.95,5.34,'session')
arrow((8.64,4.95),(8.64,5.73)); note(9.57,5.34,'credential operation')
arrow((11.96,5.73),(11.96,4.95)); note(12.46,5.34,'request')
arrow((3.45,4.49),(3.87,4.49))
# Four logical connections into Vault.
box(2.05,1.94,8.1,1.02,'Digital Vault','Protected credential storage & controlled access',
    fill='#174B5A',border='#174B5A',fg='#FFFFFF')
for sx,ex in [(2.0,3.2),(5.32,5.0),(8.64,7.0),(11.96,9.0)]:
    arrow((sx,4.03),(ex,2.96))
note(7.02,3.48,'Vault interactions')
box(4.62,.38,3.0,.9,'DR Vault','Recovery capability',fill='#D8EDE7',border='#8AB3A9')
arrow((6.1,1.94),(6.1,1.28),color='#26816F'); note(7.65,1.62,'monitored replication')
ax.text(13.48,.25,'Conceptual only · not a deployment or network specification',fontsize=9,
        ha='right',color='#657989')
plt.subplots_adjust(left=0,right=1,bottom=0,top=1)
fig.savefig(Path(__file__).with_name('pam-reference-architecture.png'),facecolor=fig.get_facecolor())
