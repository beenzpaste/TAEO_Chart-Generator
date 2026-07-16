import matplotlib.pyplot as plt
import numpy as np

import os
dir_code = os.getcwd()
OUTPUT_DIR = dir_code +"/output/"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# ==============================================================================
# FIGURE 1: Migration & Talent Attraction Trends
# ==============================================================================
fig, ax1 = plt.subplots(figsize=(10, 6))

# Data
years = ['2021', '2022', '2023', '2024', '2025 (Est.)']
net_migration = [4200, 5800, 6900, 7400, 8193] # IRS Net Domestic Flows
remote_workers = [1200, 2100, 2900, 3600, 4000] # Tulsa Remote Cumulative Track

# Structural alignment geometry
x = np.arange(len(years))
width = 0.35

# Build custom themed data plots
rects1 = ax1.bar(x - width/2, net_migration, width, label='Net Domestic In-Migration', color='#0f4c81')
rects2 = ax1.bar(x + width/2, remote_workers, width, label='Tulsa Remote Cumulative Participants', color='#1f77b4')

# Typography and administrative layout variables
ax1.set_ylabel('Number of Residents / Participants', fontsize=12, color='#333333')
ax1.set_title('Tulsa MSA Migration & Talent Attraction Trends', fontsize=16, pad=20, color='#111111')
ax1.set_xticks(x)
ax1.set_xticklabels(years, fontsize=11)
ax1.legend(loc='upper left', fontsize=11, frameon=True)
ax1.grid(axis='y', linestyle='--', alpha=0.7)

# Automated dynamic value labeling function
def autolabel(rects, is_migration):
    for rect in rects:
        height = rect.get_height()
        label = f'+{height:,}' if is_migration else f'{height:,}'
        ax1.annotate(label,
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)

# Inject precision numerical values onto layout
autolabel(rects1, True)
autolabel(rects2, False)

# Final formatting rendering step
plt.tight_layout()
plt.savefig(OUTPUT_DIR + 'tulsa_migration_trends.png', dpi=300)
print("Plot saved successfully!")

# ==============================================================================
# FIGURE 2: Cost Advantage vs. National Average (Horizontal Style)
# ==============================================================================
fig2, ax2 = plt.subplots(figsize=(10, 6))

# Data points
cost_cats = ["Overall Cost of Living", "Rent", "Median home", "Transportation", "Electricity", "Commercial Real Estate"]
cost_vals = [-7, -36, -42, -17, -40, -55]

# Geometry
y_pos = np.arange(len(cost_cats))
rects_cost = ax2.barh(y_pos, cost_vals, height=0.5, color='#0f4c81')

# Thick, prominent national average baseline at 0%
ax2.axvline(x=0, color='#d9534f', linestyle='-', linewidth=2.5, label='National Average (0%)')

# Setting layout variables and labels
ax2.set_xlabel('% Below National Average', fontsize=12, color='#333333')
ax2.set_title('Tulsa Cost Advantage vs. National Average', fontsize=16, pad=20, color='#111111')
ax2.set_yticks(y_pos)
ax2.set_yticklabels(cost_cats, fontsize=11)

# Setting graph width, grid type, and legend
ax2.set_xlim(-65, 5)
ax2.grid(axis='x', linestyle='--', alpha=0.7)
ax2.legend(loc='lower right', frameon=True, fontsize=10)

# Invert axis to place largest savings/discounts at the top
ax2.invert_yaxis()

# Dynamic value overlay positioning logic
for rect in rects_cost:
    width = rect.get_width()
    ax2.annotate(f'{width}%',
                xy=(width, rect.get_y() + rect.get_height() / 2),
                xytext=(5, 0),  
                textcoords="offset points",
                ha='left', va='center', fontsize=11,
                color='white')

plt.tight_layout()
plt.savefig(OUTPUT_DIR + 'tulsa_cost_of_living.png', dpi=300)
plt.close()

# ==============================================================================
# FIGURE 3: Wage Environment (Tulsa MSA vs. United States)
# ==============================================================================
fig3, ax3 = plt.subplots(figsize=(7, 6))

# Data
wage_occs = ["Petroleum\noperators", "Engineering\nservices", "All\noccupations"]
wage_tul = [47.51, 39.29, 27.52]
wage_us = [43.74, 39.87, 32.66]

# Sort categories dynamically descending by local Tulsa hourly rates
sorted_wage_idx = np.argsort(wage_tul)[::-1]
wage_occs_sorted = [wage_occs[i] for i in sorted_wage_idx]
wage_tul_sorted = [wage_tul[i] for i in sorted_wage_idx]
wage_us_sorted = [wage_us[i] for i in sorted_wage_idx]

# Geometry
x3 = np.arange(len(wage_occs_sorted))
width3 = 0.35

# Creating distinct bars for Tulsa vs. US data
rects_w_tul = ax3.bar(x3 - width3/2, wage_tul_sorted, width3, label='Tulsa MSA', color='#0f4c81')
rects_w_us = ax3.bar(x3 + width3/2, wage_us_sorted, width3, label='United States', color='#1f77b4')

# Labels and layout variables
ax3.set_ylabel('Hourly Wage ($)', fontsize=12, color='#333333')
ax3.set_title('Wage Environment: Tulsa MSA vs. United States', fontsize=16, pad=20, color='#111111')
ax3.set_xticks(x3)
ax3.set_xticklabels(wage_occs_sorted, fontsize=11)
ax3.legend(loc='upper right', fontsize=11, frameon=True)
ax3.grid(axis='y', linestyle='--', alpha=0.7)

# Function for annotations within graph for each data bar
def autolabel_wages(rects):
    for rect in rects:
        height = rect.get_height()
        ax3.annotate(f'${height:,.2f}',
                    xy=(rect.get_x() + rect.get_width() / 2, height),
                    xytext=(0, 3),  
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=10)

# Applying function to both Tulsa and US data bars
autolabel_wages(rects_w_tul)
autolabel_wages(rects_w_us)

plt.tight_layout()
plt.savefig(OUTPUT_DIR + 'tulsa_wage_comparison.png', dpi=300)
plt.close()

print("All charts generated and saved successfully!")

# ==============================================================================
# FIGURE 4: Wage Environment (Tulsa MSA vs. United States)
# ==============================================================================
fig4, ax4 = plt.subplots(figsize=(11, 6))

# Data normalized to include percentages and raw concentration multipliers (LQ)
sectors = [
    "Trade, Transportation, & Utilities",
    "Education & Health Services",
    "Professional & Business Services",
    "Government & Public Administration",
    "Manufacturing (Aerospace/Heavy)",
    "Leisure & Hospitality (Tourism)",
    "Financial Activities & Real Estate",
    "Natural Resources, Mining, & Other"
]
grp_shares = [20.1, 17.6, 14.1, 12.3, 11.6, 9.8, 5.2, 9.3]
location_quotients = [1.14, 0.99, 0.93, 1.05, 1.45, 1.01, 0.69, 1.16]

# Sort by GRP Share descending to give clean visual structure
sorted_idx = np.argsort(grp_shares)
sectors_s = [sectors[i] for i in sorted_idx]
shares_s = [grp_shares[i] for i in sorted_idx]
lq_s = [location_quotients[i] for i in sorted_idx]

y_pos = np.arange(len(sectors_s))

# Plot bars - using primary corporate navy blue
rects = ax4.barh(y_pos, shares_s, height=0.6, color='#0f4c81', edgecolor='none')

# Design adjustments
ax4.set_xlabel('% Share of Total Nominal GRP ($59.3B)', fontsize=12,  color='#333333', labelpad=15)
ax4.set_title('Tulsa County Macroeconomic Output & Specialization Density', fontsize=16, pad=25, color='#111111')
ax4.set_yticks(y_pos)
ax4.set_yticklabels(sectors_s, fontsize=11, color='#333333')
ax4.set_xlim(0, 26)
ax4.grid(axis='x', linestyle='--', alpha=0.5)

# Dual-data overlay labeling logic
for idx, rect in enumerate(rects):
    width = rect.get_width()
    lq_val = lq_s[idx]
    
    # Highlight high-density outlier sectors (LQ > 1.10) in a callout color or bold note
    lq_text = f" (LQ: {lq_val:.2f} ★)" if lq_val > 1.10 else f" (LQ: {lq_val:.2f})"
    
    ax4.annotate(f'{width}%{lq_text}',
                xy=(width, rect.get_y() + rect.get_height() / 2),
                xytext=(8, 0),  
                textcoords="offset points",
                ha='left', va='center', fontsize=10.5, 
                fontweight='bold' if lq_val > 1.10 else 'normal',
                color='#111111' if lq_val > 1.10 else '#555555')

plt.tight_layout()
plt.savefig(OUTPUT_DIR + 'tulsa_enriched_grp_sectors.png', dpi=300)
plt.close()
print("Enriched economic sector graph created successfully!")
