#!/usr/bin/env python3
"""
Generate Figure 4: Jackknife Stability Analysis - Spectral Gap Partial Correlation
NeurIPS publication-quality figure
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from matplotlib import rcParams

# Set publication-quality parameters
rcParams['font.family'] = 'sans-serif'
rcParams['font.sans-serif'] = ['Helvetica', 'Arial', 'DejaVu Sans']
rcParams['font.size'] = 10
rcParams['axes.labelsize'] = 10
rcParams['axes.titlesize'] = 11
rcParams['xtick.labelsize'] = 9
rcParams['ytick.labelsize'] = 10
rcParams['legend.fontsize'] = 10
rcParams['figure.titlesize'] = 12
rcParams['axes.linewidth'] = 1.0
rcParams['xtick.major.width'] = 0.8
rcParams['ytick.major.width'] = 0.8
rcParams['xtick.major.size'] = 4
rcParams['ytick.major.size'] = 4

# Data for left panel - Partial Correlations (leave-one-out)
databases = ['rel-amazon', 'rel-hm', 'rel-salt', 'rel-event', 'rel-arxiv',
             'rel-stack', 'rel-avito', 'rel-f1', 'rel-ratebeer', 'rel-trial']
partial_corr = [0.857, 0.805, 0.815, 0.924, 0.973, -0.143, 0.829, 0.952, 0.749, 0.924]
rho_full = 0.861

# Data for right panel - DFBETA Influence
influence = [0.004, 0.057, 0.047, -0.063, -0.111, 1.004, 0.032, -0.091, 0.112, -0.062]
threshold = 0.2

# Create figure with two panels
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))
fig.patch.set_facecolor('white')

# Color array - blue for most, red for rel-stack (index 5)
colors_left = ['steelblue'] * 10
colors_left[5] = 'red'
colors_right = ['steelblue'] * 10
colors_right[5] = 'red'

x_pos = np.arange(len(databases))

# ===== LEFT PANEL: Partial Correlations =====
bars1 = ax1.bar(x_pos, partial_corr, color=colors_left, width=0.7, edgecolor='black', linewidth=0.5)

# Add horizontal line for full sample correlation
ax1.axhline(y=rho_full, color='red', linestyle='--', linewidth=2, label=f'Full sample (ρ={rho_full}, p=0.001)', zorder=5)

# Formatting left panel
ax1.set_ylabel('Partial Correlation (ρ)', fontsize=10, fontweight='normal')
ax1.set_xlabel('Database', fontsize=10, fontweight='normal')
ax1.set_title('Partial Correlation After Removing Each Database', fontsize=11, fontweight='normal', pad=10)
ax1.set_xticks(x_pos)
ax1.set_xticklabels(databases, rotation=45, ha='right', fontsize=9)
ax1.set_ylim(-0.5, 1.0)
ax1.set_yticks(np.arange(-0.5, 1.1, 0.25))
ax1.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
ax1.set_axisbelow(True)
ax1.legend(loc='lower left', fontsize=9, framealpha=0.95)

# Add value labels on bars (top of each bar)
for i, (bar, val) in enumerate(zip(bars1, partial_corr)):
    height = bar.get_height()
    y_pos = height + 0.03 if height > 0 else height - 0.06
    ax1.text(bar.get_x() + bar.get_width()/2., y_pos, f'{val:.3f}',
             ha='center', va='bottom' if height > 0 else 'top', fontsize=8, fontweight='normal')

# ===== RIGHT PANEL: Influence (DFBETA) =====
bars2 = ax2.bar(x_pos, influence, color=colors_right, width=0.7, edgecolor='black', linewidth=0.5)

# Add horizontal dashed line for sensitivity threshold
ax2.axhline(y=threshold, color='black', linestyle='--', linewidth=2, label=f'Sensitivity threshold ({threshold})', zorder=5)

# Formatting right panel
ax2.set_ylabel('Influence (DFBETA)', fontsize=10, fontweight='normal')
ax2.set_xlabel('Database', fontsize=10, fontweight='normal')
ax2.set_title('Influence Measure (DFBETA)', fontsize=11, fontweight='normal', pad=10)
ax2.set_xticks(x_pos)
ax2.set_xticklabels(databases, rotation=45, ha='right', fontsize=9)
ax2.set_ylim(-0.2, 1.2)
ax2.set_yticks(np.arange(-0.2, 1.4, 0.2))
ax2.grid(axis='y', alpha=0.3, linestyle='-', linewidth=0.5)
ax2.set_axisbelow(True)
ax2.legend(loc='upper right', fontsize=9, framealpha=0.95)

# Add value labels on bars
for i, (bar, val) in enumerate(zip(bars2, influence)):
    height = bar.get_height()
    y_pos = height + 0.03 if height > 0 else height - 0.06
    ax2.text(bar.get_x() + bar.get_width()/2., y_pos, f'{val:.3f}',
             ha='center', va='bottom' if height > 0 else 'top', fontsize=8, fontweight='normal')

# Add main title and subtitle
fig.suptitle('Jackknife Stability Analysis: Spectral Gap Partial Correlation',
             fontsize=13, fontweight='bold', y=0.98)
fig.text(0.5, 0.94, 'Removing rel-stack collapses ρ from 0.861 to −0.143. Influence measure shows rel-stack dominates (DFBETA=1.004, threshold=0.2).',
         ha='center', fontsize=9, style='normal', wrap=True)

# Adjust layout
plt.tight_layout(rect=[0, 0, 1, 0.92])
plt.subplots_adjust(left=0.08, right=0.95, top=0.88, bottom=0.15, wspace=0.35)

# Save iteration - dynamically determine iteration number
import os
import glob

existing_files = glob.glob('/workspace/runs/run__20260304_130505/4_gen_paper_repo/figures/fig_4_all/fig_4_v0_it*.png')
iteration_num = len(existing_files) + 1
output_path = f'/workspace/runs/run__20260304_130505/4_gen_paper_repo/figures/fig_4_all/fig_4_v0_it{iteration_num}.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print(f"Saved iteration {iteration_num}: {output_path}")

plt.close()

print("Figure generation complete!")
