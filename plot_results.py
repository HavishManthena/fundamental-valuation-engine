# Rebuild the chart from recorded numerical results.
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

base=Path(__file__).parent
d=json.loads((base/'results/demo.json').read_text())
bg='#101722'; fg='#e6edf3'; blue='#76a9ff'; teal='#50d8b2'; gray='#8392a7'
fig,ax=plt.subplots(figsize=(8.0,4.1),dpi=125)
fig.patch.set_facecolor(bg); ax.set_facecolor(bg)
ax.tick_params(colors=fg,labelsize=9)
ax.xaxis.label.set_color(fg); ax.yaxis.label.set_color(fg)
for spine in ax.spines.values(): spine.set_color('#354155')
ax.grid(axis='y',color='#354155',alpha=.5); ax.set_axisbelow(True)

v=np.asarray(d['per_share_sensitivity']); im=ax.imshow(v,cmap='viridis',aspect='auto')
ax.set_xticks(range(v.shape[1]),[f'{100*g:.1f}%' for g in d['growth_grid']]); ax.set_yticks(range(v.shape[0]),[f'{100*g:.1f}%' for g in d['discount_grid']])
ax.set_xlabel('Terminal growth'); ax.set_ylabel('WACC')
for i in range(v.shape[0]):
    for j in range(v.shape[1]): ax.text(j,i,f'{v[i,j]:.2f}',ha='center',va='center',color='white' if v[i,j]<(v.min()+v.max())/2 else '#0b1120')

ax.set_title('DCF sensitivity to WACC and terminal growth',loc='left',color=fg,pad=13,fontsize=14,fontweight='bold')
fig.text(.11,.025,'Synthetic / hypothetical inputs • reproducible experiment',color='#a7b6c8',fontsize=9)
fig.tight_layout(rect=(0,.05,1,1))
fig.savefig(base/'results/figure.png',facecolor=bg)
plt.close(fig)
