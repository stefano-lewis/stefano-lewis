"""Opcional. Requiere matplotlib y resultados.csv."""
from pathlib import Path
import csv
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
root = Path(__file__).resolve().parent
with (root/'resultados.csv').open() as f:
    rows=list(csv.DictReader(f))
navy='#0b192f'
white='#f4f8ff'
soft='#afc6df'
teal='#50e0c1'
blue='#7eb9ff'
fig=plt.figure(figsize=(12,5.7),facecolor=navy)
def label(x,y,s,size,color=white,weight='normal'):
    fig.text(x,y,s,fontsize=size,color=color,weight=weight)
label(.055,.91,'RETAIL    /    EXPERIMENTO SIMULADO                                    30 000 VISITAS     •     3 GRUPOS',11,teal,'bold')
label(.055,.79,'¿Qué cupón deja más margen por visita?',25,white,'bold')
label(.055,.71,'Cambio frente al grupo sin cupón, en soles por visitante asignado',14,soft)
ax=fig.add_axes([.24,.25,.53,.36],facecolor=navy)
ax.set_xlim(-2.35,3.6)
ax.set_ylim(-.6,1.6)
ax.axvline(0,color=soft,ls='--',lw=1.3)
for i,(r,c) in enumerate(zip(rows[1:],[teal,blue])):
    v,lo,hi=[float(r[k]) for k in ('delta_margen','inferior','superior')]
    ax.errorbar(v,1-i,xerr=[[v-lo],[hi-v]],fmt='o',color=c,lw=3,capsize=6,ms=12)
    y=.495-.164*i
    label(.055,y,['Cupón S/ 15','Cupón S/ 30'][i],16,white,'bold')
    label(.79,y,f'{v:+.2f}',18,c,'bold')
    label(.79,y-.046,f'[{lo:.2f}, {hi:.2f}]',11,soft)
ax.set_yticks([])
ax.set_xticks(range(-2,4))
ax.tick_params(colors=soft,labelsize=11,length=0)
ax.spines[:].set_visible(False)
label(.055,.105,'El cupón de S/ 15 supera al control. El intervalo del cupón de S/ 30 incluye el cero.',14,white,'bold')
label(.055,.045,'Intervalos simultáneos aproximados del 95 % con ajuste de Bonferroni. Datos sintéticos.',11,soft)
fig.savefig(root/'margen.png',dpi=150)
