import io
import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.set_page_config(page_title="Tulsa Economic Charts", layout="wide")

st.title("Tulsa Economic Charts")
st.caption("Edit the numbers in the sidebar for each chart, then download the PNG. "
           "The plotting code is identical to the original script — only the input "
           "values are now adjustable instead of hardcoded.")

def download_button_for_fig(fig, filename, key):
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=300, bbox_inches="tight")
    st.download_button(
        label="Download PNG",
        data=buf.getvalue(),
        file_name=filename,
        mime="image/png",
        key=key,
    )

tab1, tab2, tab3, tab4 = st.tabs([
    "1. Migration & Talent",
    "2. Cost of Living",
    "3. Wage Comparison",
    "4. GRP by Sector",
])

# ==============================================================================
# FIGURE 1: Migration & Talent Attraction Trends
# ==============================================================================
with tab1:
    left, right = st.columns([1, 2])

    with left:
        st.subheader("Data")
        years = []
        net_migration = []
        remote_workers = []
        default_years = ['2021', '2022', '2023', '2024', '2025 (Est.)']
        default_migration = [4200, 5800, 6900, 7400, 8193]
        default_remote = [1200, 2100, 2900, 3600, 4000]
        for i in range(5):
            c1, c2, c3 = st.columns(3)
            years.append(c1.text_input(f"Year {i+1}", default_years[i], key=f"f1_year_{i}"))
            net_migration.append(c2.number_input("Net migration", value=default_migration[i], key=f"f1_mig_{i}"))
            remote_workers.append(c3.number_input("Remote workers", value=default_remote[i], key=f"f1_rem_{i}"))

    with right:
        fig, ax1 = plt.subplots(figsize=(10, 6))

        x = np.arange(len(years))
        width = 0.35

        rects1 = ax1.bar(x - width/2, net_migration, width, label='Net Domestic In-Migration', color='#0f4c81')
        rects2 = ax1.bar(x + width/2, remote_workers, width, label='Tulsa Remote Cumulative Participants', color='#1f77b4')

        ax1.set_ylabel('Number of Residents / Participants', fontsize=12, color='#333333')
        ax1.set_title('Tulsa MSA Migration & Talent Attraction Trends', fontsize=16, pad=20, color='#111111')
        ax1.set_xticks(x)
        ax1.set_xticklabels(years, fontsize=11)
        ax1.legend(loc='upper left', fontsize=11, frameon=True)
        ax1.grid(axis='y', linestyle='--', alpha=0.7)

        def autolabel(rects, is_migration):
            for rect in rects:
                height = rect.get_height()
                label = f'+{height:,.0f}' if is_migration else f'{height:,.0f}'
                ax1.annotate(label,
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=10)

        autolabel(rects1, True)
        autolabel(rects2, False)

        plt.tight_layout()
        st.pyplot(fig)
        download_button_for_fig(fig, "tulsa_migration_trends.png", "dl_fig1")

# ==============================================================================
# FIGURE 2: Cost Advantage vs. National Average (Horizontal Style)
# ==============================================================================
with tab2:
    left, right = st.columns([1, 2])

    default_cost_cats = ["Overall Cost of Living", "Rent", "Median home", "Transportation", "Electricity", "Commercial Real Estate"]
    default_cost_vals = [-7, -36, -42, -17, -40, -55]

    with left:
        st.subheader("Data")
        cost_cats = []
        cost_vals = []
        for i in range(6):
            c1, c2 = st.columns([2, 1])
            cost_cats.append(c1.text_input(f"Category {i+1}", default_cost_cats[i], key=f"f2_cat_{i}"))
            cost_vals.append(c2.number_input("% vs US", value=float(default_cost_vals[i]), key=f"f2_val_{i}"))

    with right:
        fig2, ax2 = plt.subplots(figsize=(10, 6))

        y_pos = np.arange(len(cost_cats))
        rects_cost = ax2.barh(y_pos, cost_vals, height=0.5, color='#0f4c81')

        ax2.axvline(x=0, color='#d9534f', linestyle='-', linewidth=2.5, label='National Average (0%)')

        ax2.set_xlabel('% Below National Average', fontsize=12, color='#333333')
        ax2.set_title('Tulsa Cost Advantage vs. National Average', fontsize=16, pad=20, color='#111111')
        ax2.set_yticks(y_pos)
        ax2.set_yticklabels(cost_cats, fontsize=11)

        min_val = min(cost_vals + [0])
        ax2.set_xlim(min_val - 10, 5)
        ax2.grid(axis='x', linestyle='--', alpha=0.7)
        ax2.legend(loc='lower right', frameon=True, fontsize=10)

        ax2.invert_yaxis()

        for rect in rects_cost:
            width = rect.get_width()
            ax2.annotate(f'{width:.0f}%',
                        xy=(width, rect.get_y() + rect.get_height() / 2),
                        xytext=(5, 0),
                        textcoords="offset points",
                        ha='left', va='center', fontsize=11,
                        color='white')

        plt.tight_layout()
        st.pyplot(fig2)
        download_button_for_fig(fig2, "tulsa_cost_of_living.png", "dl_fig2")

# ==============================================================================
# FIGURE 3: Wage Environment (Tulsa MSA vs. United States)
# ==============================================================================
with tab3:
    left, right = st.columns([1, 2])

    default_wage_occs = ["Petroleum operators", "Engineering services", "All occupations"]
    default_wage_tul = [47.51, 39.29, 27.52]
    default_wage_us = [43.74, 39.87, 32.66]

    with left:
        st.subheader("Data")
        wage_occs = []
        wage_tul = []
        wage_us = []
        for i in range(3):
            c1, c2, c3 = st.columns(3)
            wage_occs.append(c1.text_input(f"Occupation {i+1}", default_wage_occs[i], key=f"f3_occ_{i}"))
            wage_tul.append(c2.number_input("Tulsa $/hr", value=float(default_wage_tul[i]), key=f"f3_tul_{i}"))
            wage_us.append(c3.number_input("US $/hr", value=float(default_wage_us[i]), key=f"f3_us_{i}"))

    with right:
        fig3, ax3 = plt.subplots(figsize=(7, 6))

        wage_occs_labels = [o.replace(" ", "\n", 1) for o in wage_occs]

        sorted_wage_idx = np.argsort(wage_tul)[::-1]
        wage_occs_sorted = [wage_occs_labels[i] for i in sorted_wage_idx]
        wage_tul_sorted = [wage_tul[i] for i in sorted_wage_idx]
        wage_us_sorted = [wage_us[i] for i in sorted_wage_idx]

        x3 = np.arange(len(wage_occs_sorted))
        width3 = 0.35

        rects_w_tul = ax3.bar(x3 - width3/2, wage_tul_sorted, width3, label='Tulsa MSA', color='#0f4c81')
        rects_w_us = ax3.bar(x3 + width3/2, wage_us_sorted, width3, label='United States', color='#1f77b4')

        ax3.set_ylabel('Hourly Wage ($)', fontsize=12, color='#333333')
        ax3.set_title('Wage Environment: Tulsa MSA vs. United States', fontsize=16, pad=20, color='#111111')
        ax3.set_xticks(x3)
        ax3.set_xticklabels(wage_occs_sorted, fontsize=11)
        ax3.legend(loc='upper right', fontsize=11, frameon=True)
        ax3.grid(axis='y', linestyle='--', alpha=0.7)

        def autolabel_wages(rects):
            for rect in rects:
                height = rect.get_height()
                ax3.annotate(f'${height:,.2f}',
                            xy=(rect.get_x() + rect.get_width() / 2, height),
                            xytext=(0, 3),
                            textcoords="offset points",
                            ha='center', va='bottom', fontsize=10)

        autolabel_wages(rects_w_tul)
        autolabel_wages(rects_w_us)

        plt.tight_layout()
        st.pyplot(fig3)
        download_button_for_fig(fig3, "tulsa_wage_comparison.png", "dl_fig3")

# ==============================================================================
# FIGURE 4: GRP by Sector & Location Quotient
# ==============================================================================
with tab4:
    left, right = st.columns([1, 2])

    default_sectors = [
        "Trade, Transportation, & Utilities",
        "Education & Health Services",
        "Professional & Business Services",
        "Government & Public Administration",
        "Manufacturing (Aerospace/Heavy)",
        "Leisure & Hospitality (Tourism)",
        "Financial Activities & Real Estate",
        "Natural Resources, Mining, & Other"
    ]
    default_shares = [20.1, 17.6, 14.1, 12.3, 11.6, 9.8, 5.2, 9.3]
    default_lqs = [1.14, 0.99, 0.93, 1.05, 1.45, 1.01, 0.69, 1.16]

    with left:
        st.subheader("Data")
        total_grp = st.number_input("Total nominal GRP ($B)", value=59.3, key="f4_total")
        sectors = []
        grp_shares = []
        location_quotients = []
        for i in range(8):
            c1, c2, c3 = st.columns([2, 1, 1])
            sectors.append(c1.text_input(f"Sector {i+1}", default_sectors[i], key=f"f4_sec_{i}"))
            grp_shares.append(c2.number_input("% share", value=float(default_shares[i]), key=f"f4_share_{i}"))
            location_quotients.append(c3.number_input("LQ", value=float(default_lqs[i]), key=f"f4_lq_{i}"))

    with right:
        fig4, ax4 = plt.subplots(figsize=(11, 6))

        sorted_idx = np.argsort(grp_shares)
        sectors_s = [sectors[i] for i in sorted_idx]
        shares_s = [grp_shares[i] for i in sorted_idx]
        lq_s = [location_quotients[i] for i in sorted_idx]

        y_pos = np.arange(len(sectors_s))

        rects = ax4.barh(y_pos, shares_s, height=0.6, color='#0f4c81', edgecolor='none')

        ax4.set_xlabel(f'% Share of Total Nominal GRP (${total_grp:.1f}B)', fontsize=12, color='#333333', labelpad=15)
        ax4.set_title('Tulsa County Macroeconomic Output & Specialization Density', fontsize=16, pad=25, color='#111111')
        ax4.set_yticks(y_pos)
        ax4.set_yticklabels(sectors_s, fontsize=11, color='#333333')
        ax4.set_xlim(0, max(shares_s) + 6)
        ax4.grid(axis='x', linestyle='--', alpha=0.5)

        for idx, rect in enumerate(rects):
            width = rect.get_width()
            lq_val = lq_s[idx]
            lq_text = f" (LQ: {lq_val:.2f} \u2605)" if lq_val > 1.10 else f" (LQ: {lq_val:.2f})"
            ax4.annotate(f'{width}%{lq_text}',
                        xy=(width, rect.get_y() + rect.get_height() / 2),
                        xytext=(8, 0),
                        textcoords="offset points",
                        ha='left', va='center', fontsize=10.5,
                        fontweight='bold' if lq_val > 1.10 else 'normal',
                        color='#111111' if lq_val > 1.10 else '#555555')

        plt.tight_layout()
        st.pyplot(fig4)
        download_button_for_fig(fig4, "tulsa_enriched_grp_sectors.png", "dl_fig4")
