#!/usr/bin/env python3
"""
Generate a publication-quality forest plot for meta-analysis figure.
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Set font to sans-serif
plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Liberation Sans', 'sans-serif']

# Create figure with wider aspect ratio
fig, ax = plt.subplots(figsize=(15, 8))

# Define the study data
studies_data = [
    {
        'label': 'Study 1: Synthetic',
        'sublabel': 'Iteration 2, N=18',
        'point': -0.404,
        'ci_low': -0.960,
        'ci_high': 0.152,
        'stat1': 'r = −0.404',
        'stat2': '95% CI [−0.960, 0.152]',
        'stat3': 'p=0.048*'
    },
    {
        'label': 'Study 2: RelBench',
        'sublabel': 'Iteration 2, N=10',
        'point': -0.187,
        'ci_low': -0.780,
        'ci_high': 0.596,
        'stat1': 'ρ = −0.187',
        'stat2': '95% CI [−0.780, 0.596]',
        'stat3': 'p=0.604'
    }
]

combined_data = {
    'label': 'Combined Effect',
    'sublabel': 'Random-effects Model',
    'point': -0.339,
    'ci_low': -0.647,
    'ci_high': 0.065,
    'stat1': 'r = −0.339',
    'stat2': '95% CI [−0.647, 0.065]',
    'stat3': 'p=0.076'
}

# Y positions for studies and combined
y_study1 = 5
y_study2 = 3
y_combined = 1

# X-axis range
x_min, x_max = -1.0, 1.0
ax.set_xlim(x_min - 0.2, x_max + 1.2)
ax.set_ylim(0, 7)

# Draw vertical line at x=0 (no effect)
ax.axvline(x=0, color='black', linestyle='--', linewidth=1.5, zorder=1, alpha=0.6)

# Draw study 1 CI and point
ci_line_width = 2.5
cap_height = 0.2

# Study 1
ax.plot([studies_data[0]['ci_low'], studies_data[0]['ci_high']], [y_study1, y_study1],
        'darkblue', linewidth=ci_line_width, zorder=2)
ax.plot([studies_data[0]['ci_low'], studies_data[0]['ci_low']],
        [y_study1 - cap_height, y_study1 + cap_height], 'darkblue', linewidth=ci_line_width, zorder=2)
ax.plot([studies_data[0]['ci_high'], studies_data[0]['ci_high']],
        [y_study1 - cap_height, y_study1 + cap_height], 'darkblue', linewidth=ci_line_width, zorder=2)
ax.plot(studies_data[0]['point'], y_study1, 'o', color='darkblue', markersize=10, zorder=3)

# Study 2
ax.plot([studies_data[1]['ci_low'], studies_data[1]['ci_high']], [y_study2, y_study2],
        'darkblue', linewidth=ci_line_width, zorder=2)
ax.plot([studies_data[1]['ci_low'], studies_data[1]['ci_low']],
        [y_study2 - cap_height, y_study2 + cap_height], 'darkblue', linewidth=ci_line_width, zorder=2)
ax.plot([studies_data[1]['ci_high'], studies_data[1]['ci_high']],
        [y_study2 - cap_height, y_study2 + cap_height], 'darkblue', linewidth=ci_line_width, zorder=2)
ax.plot(studies_data[1]['point'], y_study2, 'o', color='darkblue', markersize=10, zorder=3)

# Combined effect as diamond
diamond = patches.Polygon([
    [combined_data['ci_low'], y_combined],
    [combined_data['point'], y_combined + 0.35],
    [combined_data['ci_high'], y_combined],
    [combined_data['point'], y_combined - 0.35]
], closed=True, facecolor='darkred', edgecolor='darkred', linewidth=2.5, alpha=0.8, zorder=3)
ax.add_patch(diamond)

# Add study labels on the left side
label_x = -0.92
ax.text(label_x, y_study1 + 0.2, studies_data[0]['label'], fontsize=12, fontweight='bold',
        ha='right', va='center', family='sans-serif')
ax.text(label_x, y_study1 - 0.35, studies_data[0]['sublabel'], fontsize=10,
        ha='right', va='center', family='sans-serif', style='italic', color='gray')

ax.text(label_x, y_study2 + 0.2, studies_data[1]['label'], fontsize=12, fontweight='bold',
        ha='right', va='center', family='sans-serif')
ax.text(label_x, y_study2 - 0.35, studies_data[1]['sublabel'], fontsize=10,
        ha='right', va='center', family='sans-serif', style='italic', color='gray')

ax.text(label_x, y_combined + 0.2, combined_data['label'], fontsize=12, fontweight='bold',
        ha='right', va='center', family='sans-serif', color='darkred')
ax.text(label_x, y_combined - 0.35, combined_data['sublabel'], fontsize=10,
        ha='right', va='center', family='sans-serif', style='italic', color='gray')

# Add statistics on the right side - well spaced to avoid inset overlap
stat_x = 1.15

# Study 1 stats
ax.text(stat_x, y_study1 + 0.2, studies_data[0]['stat1'], fontsize=11, fontweight='bold',
        ha='left', va='center', family='sans-serif')
ax.text(stat_x, y_study1 - 0.1, studies_data[0]['stat2'], fontsize=10,
        ha='left', va='center', family='sans-serif')
ax.text(stat_x, y_study1 - 0.4, studies_data[0]['stat3'], fontsize=10,
        ha='left', va='center', family='sans-serif', color='darkblue', fontweight='bold')

# Study 2 stats
ax.text(stat_x, y_study2 + 0.2, studies_data[1]['stat1'], fontsize=11, fontweight='bold',
        ha='left', va='center', family='sans-serif')
ax.text(stat_x, y_study2 - 0.1, studies_data[1]['stat2'], fontsize=10,
        ha='left', va='center', family='sans-serif')
ax.text(stat_x, y_study2 - 0.4, studies_data[1]['stat3'], fontsize=10,
        ha='left', va='center', family='sans-serif', color='darkblue')

# Combined stats
ax.text(stat_x, y_combined + 0.2, combined_data['stat1'], fontsize=11, fontweight='bold',
        ha='left', va='center', family='sans-serif', color='darkred')
ax.text(stat_x, y_combined - 0.1, combined_data['stat2'], fontsize=10,
        ha='left', va='center', family='sans-serif', color='darkred')
ax.text(stat_x, y_combined - 0.4, combined_data['stat3'], fontsize=10,
        ha='left', va='center', family='sans-serif', color='darkred', fontweight='bold')

# X-axis
ax.set_xlabel('Correlation (r, ρ)', fontsize=13, fontweight='bold', family='sans-serif')
ax.set_xticks([-1.0, -0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8, 1.0])
ax.set_xticklabels(['-1.0', '-0.8', '-0.6', '-0.4', '-0.2', '0', '0.2', '0.4', '0.6', '0.8', '1.0'],
                    fontsize=11, family='sans-serif')

# Remove y-axis
ax.set_yticks([])
ax.spines['left'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['top'].set_visible(False)
ax.spines['bottom'].set_linewidth(1.5)

# Title
title_text = 'Meta-Analysis: Combined Effect of Trophic Coherence q on GNN Advantage'
fig.suptitle(title_text, fontsize=14, fontweight='bold', y=0.98, family='sans-serif')

# Subtitle with key findings
subtitle_text = 'r_combined = −0.339 (95% CI [−0.647, 0.065], p = 0.076). Heterogeneity: I² = 0%'
fig.text(0.5, 0.94, subtitle_text, ha='center', va='top', fontsize=11,
         family='sans-serif', style='italic', color='darkslategray')

# Power analysis inset box positioned in upper right, outside main plot area
inset_ax = fig.add_axes([0.60, 0.60, 0.38, 0.30])
inset_ax.axis('off')

# Create clean power analysis text
power_lines = [
    'Power Analysis',
    '─' * 35,
    '',
    '• N=10 can detect |ρ| > 0.785 at 80% power',
    '',
    '• Observed ρ = −0.187 has only 7% power',
    '',
    '• Need N=47 to detect r=0.4 at 80% power'
]
power_text = '\n'.join(power_lines)

inset_ax.text(0.5, 0.95, power_text, fontsize=9.5, ha='center', va='top',
              family='sans-serif', transform=inset_ax.transAxes,
              bbox=dict(boxstyle='round,pad=1.0', facecolor='lightyellow',
                       edgecolor='darkgray', linewidth=1.5, alpha=0.92),
              linespacing=1.7)

# Add meta-analysis details at bottom
details_text = 'Meta-analysis: Fisher χ²(4)=8.463, p=0.076 | Studies show weak, non-significant combined effect'
fig.text(0.5, 0.01, details_text, ha='center', va='bottom', fontsize=9,
         family='sans-serif', style='italic', color='darkslategray')

plt.subplots_adjust(left=0.15, right=0.95, top=0.92, bottom=0.06)

# Save the figure
output_path = '/workspace/runs/run__20260304_130505/4_gen_paper_repo/figures/fig_3_all/fig_3_v0_it3.png'
plt.savefig(output_path, dpi=300, bbox_inches='tight', facecolor='white', edgecolor='none')
print(f"Figure saved to: {output_path}")

plt.close()
