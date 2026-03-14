import pandas as pd
from datetime import date


# ICC full member country codes for filtering
FULL_MEMBER_COUNTRIES = {
    "IND",  # India
    "AUS",  # Australia
    "PAK",  # Pakistan
    "NZ",   # New Zealand
    "SA",   # South Africa
    "SL",   # Sri Lanka
    "WI",   # West Indies
    "ENG",  # England
    "ZIM",  # Zimbabwe
    "BAN",  # Bangladesh
    "AFG",  # Afghanistan
}


def parse_player_and_country(player_raw: str) -> tuple[str, str]:
    """Split 'Name (TAG/COUNTRY)' into clean name and primary country code."""
    if "(" not in player_raw:
        return player_raw.strip(), "Unknown"

    name = player_raw.split("(")[0].strip()
    countries = player_raw.split("(")[1].rstrip(")").strip()
    country_list = countries.split("/")

    # Filter out regional/combined tags, keep the actual team code
    skip_tags = {"Asia", "ICC", "Afr", "World"}
    actual = [c for c in country_list if c not in skip_tags]
    country = actual[0] if actual else country_list[0]
    return name, country


def build_rising_stars_df(csv_path: str) -> pd.DataFrame:
    """Load full dataset from CSV and return filtered rising stars DataFrame."""
    df = build_full_bowling_df(csv_path)

    # Rising star criteria (see README/RISING_STARS.md):
    # - Career started 2017 or later
    # - Still active (span ends 2024-2026)
    # - Under 300 wickets
    rising = df[
        (df["Start_Year"] >= 2017)
        & (df["End_Year"] >= 2024)
        & (df["End_Year"] <= 2026)
        & (df["Wickets"] < 300)
    ].copy()

    # Composite efficiency score - same weights as main analysis
    rising["Performance_Score"] = (
        rising["Average"] * 0.35
        + rising["Strike_Rate"] * 0.35
        + rising["Economy"] * 10 * 0.30
    )

    return rising


def build_full_bowling_df(csv_path: str) -> pd.DataFrame:
    """Load the complete bowling dataset from CSV with parsed fields."""
    df_raw = pd.read_csv(csv_path)

    rows: list[dict] = []
    for _, r in df_raw.iterrows():
        player_raw = str(r["Player"])
        name, country = parse_player_and_country(player_raw)

        span = str(r["Span"])
        try:
            start_year_str, end_year_str = span.split("-")
            start_year = int(start_year_str)
            end_year = int(end_year_str)
        except ValueError:
            # Skip malformed span rows
            continue

        rows.append(
            {
                "Player": name,
                "Country": country,
                "Span": span,
                "Start_Year": start_year,
                "End_Year": end_year,
                "Matches": int(r["Matches"]),
                "Wickets": int(r["Wickets"]),
                "Average": float(r["Average"]),
                "Economy": float(r["Economy"]),
                "Strike_Rate": float(r["StrikeRate"]),
                "Five_Wickets": int(r["FiveWickets"]),
                "Ten_Wickets": int(r["TenWickets"]),
            }
        )

    return pd.DataFrame(rows)


def describe_why_special(row: pd.Series) -> str:
    """Generate a short 'Why they're special' blurb based on metrics."""
    parts: list[str] = []

    if row["Strike_Rate"] <= 22:
        parts.append("Explosive strike rate")
    elif row["Strike_Rate"] <= 26:
        parts.append("Very strong strike rate")

    if row["Average"] <= 22:
        parts.append("Elite average")
    elif row["Average"] <= 26:
        parts.append("Excellent average")

    if row["Economy"] <= 4.5:
        parts.append("Extremely economical")
    elif row["Economy"] <= 5.0:
        parts.append("Economical across formats")

    if row["Wickets"] < 150:
        parts.append("Very early in career")

    if not parts:
        parts.append("Strong all-round efficiency")

    return "; ".join(parts)


def main() -> None:
    csv_path = "bowling_overall_figures.csv"
    rising = build_rising_stars_df(csv_path)
    rising_sorted = rising.sort_values("Performance_Score").reset_index(drop=True)
    rising_sorted["Overall_Rank"] = rising_sorted.index + 1

    # Subset for ICC full member countries only
    rising_full = rising_sorted[
        rising_sorted["Country"].isin(FULL_MEMBER_COUNTRIES)
    ].copy()

    print("Rising Stars Analysis - Current Bowlers on Path to Greatness")
    print("=" * 100)
    print("\nCriteria: Started career 2017+, <300 wickets, still active (2024-2026)")
    print(
        f"\nTotal rising stars found in full dataset: {len(rising_sorted)} "
        f"(from {csv_path})"
    )
    print(
        f"Of which {len(rising_full)} are from ICC full member countries.\n"
    )

    print(
        f"{'Rank':<6}{'Player':<30}{'Ctry':<6}{'Span':<12}"
        f"{'Wkts':<6}{'Avg':<7}{'SR':<7}{'Econ':<7}{'Score':<8}"
    )
    print("-" * 100)

    for idx, (_, row) in enumerate(rising_sorted.iterrows(), 1):
        print(
            f"{idx:<6}{row['Player']:<30}{row['Country']:<6}{row['Span']:<12}"
            f"{row['Wickets']:<6}{row['Average']:<7.2f}{row['Strike_Rate']:<7.1f}"
            f"{row['Economy']:<7.2f}{row['Performance_Score']:<8.2f}"
        )

    # Markdown output (overwrites existing RISING_STARS.md)
    top10 = rising_sorted.head(10).copy()
    top10_full = rising_full.head(10).copy()
    top50_full = rising_full.head(50).copy()

    fastest_sr = rising_sorted.nsmallest(5, "Strike_Rate")
    best_avg = rising_sorted.nsmallest(5, "Average")
    most_wkts = rising_sorted.nlargest(5, "Wickets")

    watch_list = (
        rising_sorted[(rising_sorted["Wickets"] < 150)]
        .nsmallest(5, "Performance_Score")
        .copy()
    )

    counts_full = top50_full["Country"].value_counts()

    today_str = date.today().isoformat()

    with open("RISING_STARS.md", "w") as f:
        f.write("# 🌟 Rising Stars - Future Bowling Greats\n\n")
        f.write(
            "**Criteria:** Started career 2017 or later, currently active "
            "(2024-2026), exceptional efficiency metrics\n\n"
        )
        f.write("---\n\n")

        # Top 10 table - all countries
        f.write("## Top 10 Rising Stars (By Performance Score)\n\n")
        f.write(
            "| Rank | Player | Country | Span | Wickets | Avg | SR | Econ | "
            "Score | Why They're Special |\n"
        )
        f.write(
            "|------|--------|---------|------|---------|-----|-------|------|"
            "-------|---------------------|\n"
        )

        for idx, (_, row) in enumerate(top10.iterrows(), 1):
            why = describe_why_special(row)
            f.write(
                f"| {idx} | **{row['Player']}** | {row['Country']} | "
                f"{row['Span']} | {row['Wickets']} | {row['Average']:.2f} | "
                f"{row['Strike_Rate']:.1f} | {row['Economy']:.2f} | "
                f"{row['Performance_Score']:.2f} | {why} |\n"
            )

        # Top 10 table - full member countries only
        f.write("\n---\n\n")
        f.write("## Top 10 Rising Stars (Full Member Countries Only)\n\n")
        f.write(
            "| Rank | Player | Country | Span | Wickets | Avg | SR | Econ | "
            "Score | Why They're Special |\n"
        )
        f.write(
            "|------|--------|---------|------|---------|-----|-------|------|"
            "-------|---------------------|\n"
        )

        for idx, (_, row) in enumerate(top10_full.iterrows(), 1):
            why = describe_why_special(row)
            f.write(
                f"| {idx} | **{row['Player']}** | {row['Country']} | "
                f"{row['Span']} | {row['Wickets']} | {row['Average']:.2f} | "
                f"{row['Strike_Rate']:.1f} | {row['Economy']:.2f} | "
                f"{row['Performance_Score']:.2f} | {why} |\n"
            )

        f.write("\n---\n\n")

        # Category breakdowns
        f.write("## 🎯 Analysis by Category\n\n")

        f.write("### **Fastest Strike Rates** (Balls per Wicket)\n")
        for i, (_, row) in enumerate(fastest_sr.iterrows(), 1):
            f.write(
                f"{i}. **{row['Player']}** ({row['Country']}) - "
                f"{row['Strike_Rate']:.1f} SR\n"
            )
        f.write("\n")

        f.write("### **Best Bowling Averages**\n")
        for i, (_, row) in enumerate(best_avg.iterrows(), 1):
            f.write(
                f"{i}. **{row['Player']}** ({row['Country']}) - "
                f"{row['Average']:.2f}\n"
            )
        f.write("\n")

        f.write("### **Most Wickets (Rising Stars)**\n")
        for i, (_, row) in enumerate(most_wkts.iterrows(), 1):
            f.write(
                f"{i}. **{row['Player']}** ({row['Country']}) - "
                f"{row['Wickets']} wickets\n"
            )
        f.write("\n---\n\n")

        # Watch list
        f.write("## ⚡ Watch List - Very Early Career (<150 wickets)\n\n")
        for i, (_, row) in enumerate(watch_list.iterrows(), 1):
            f.write(
                f"{i}. **{row['Player']}** ({row['Country']}) - "
                f"{row['Wickets']} wickets, "
                f"{row['Average']:.2f} avg, "
                f"{row['Strike_Rate']:.1f} SR, "
                f"{row['Economy']:.2f} econ\n"
            )

        f.write(
            "\nThese bowlers could be the **Rashid Khan/Bumrah** of the next "
            "generation!\n\n"
        )
        f.write("---\n\n")
        f.write(
            f"Generated automatically from `bowling_overall_figures.csv` on "
            f"{today_str}\n"
        )

    # Separate markdown focusing on full member countries (Top 50)
    with open("RISING_STARS_FULL_MEMBERS.md", "w") as f2:
        f2.write("# 🌟 Rising Stars - ICC Full Member Countries (Top 50)\n\n")
        f2.write(
            "**Criteria:** Started career 2017 or later, currently active "
            "(2024-2026), fewer than 300 wickets, and representing an "
            "ICC full member (IND, AUS, PAK, NZ, SA, SL, WI, ENG, ZIM, BAN, AFG).\n\n"
        )
        f2.write(
            f"Total rising stars identified from full-member nations: "
            f"{len(rising_full)} (showing top 50 by performance score).\n\n"
        )
        f2.write("---\n\n")

        # Top 50 table with overall ranking among all rising stars
        f2.write("## Top 50 Rising Stars (Full Members)\n\n")
        f2.write(
            "| FM Rank | Overall Rank | Player | Country | Span | Wickets | "
            "Avg | SR | Econ | Score |\n"
        )
        f2.write(
            "|---------|-------------|--------|---------|------|---------|"
            "-----|-------|------|-------|\n"
        )

        for fm_rank, (_, row) in enumerate(top50_full.iterrows(), 1):
            f2.write(
                f"| {fm_rank} | {int(row['Overall_Rank'])} | "
                f"**{row['Player']}** | {row['Country']} | {row['Span']} | "
                f"{row['Wickets']} | {row['Average']:.2f} | "
                f"{row['Strike_Rate']:.1f} | {row['Economy']:.2f} | "
                f"{row['Performance_Score']:.2f} |\n"
            )

        f2.write("\n---\n\n")

        # Country distribution within top 50
        f2.write("## 🌍 Country Distribution in Top 50 (Full Members)\n\n")
        f2.write("| Country | Count | Percentage |\n")
        f2.write("|---------|-------|------------|\n")

        for country, count in counts_full.items():
            pct = (count / len(top50_full)) * 100 if len(top50_full) else 0.0
            f2.write(f"| {country} | {count} | {pct:.1f}% |\n")

        f2.write("\n---\n\n")

        # Short narrative analysis
        f2.write("## 📊 High-Level Analysis\n\n")
        f2.write(
            "- **Depth of talent**: Full members contribute a large share of the "
            "overall rising-stars pool, with especially strong representation "
            "from Pakistan, India, England, West Indies, and Bangladesh.\n"
        )
        f2.write(
            "- **Pace vs spin balance**: The list mixes high-strike-rate quicks "
            "like **Arshdeep Singh**, **Haris Rauf**, and **Anrich Nortje** with "
            "efficient spinners such as **PW Hasaranga**, **Mujeeb Ur Rahman**, "
            "**Ajaz Patel**, and **Noman Ali**.\n"
        )
        f2.write(
            "- **Workload vs efficiency**: Some bowlers already have 200+ wickets "
            "with strong averages (e.g. **Lungi Ngidi**, **B Muzarabani**, "
            "**Mohammed Siraj**), suggesting they are translating volume into "
            "sustained efficiency rather than short bursts of form.\n"
        )
        f2.write(
            "- **Future leaders**: The combination of youth, strike rate, and "
            "economy for names like **PW Hasaranga**, **M Jansen**, "
            "**Fazalhaq Farooqi**, and **Shoriful Islam** indicates genuine "
            "all-format or white-ball spearheads for their countries going "
            "into the next decade.\n\n"
        )

        f2.write(
            f"Generated automatically from `bowling_overall_figures.csv` on "
            f"{today_str}\n"
        )

    # Associate / non-full member rising stars
    rising_assoc = rising_sorted[
        ~rising_sorted["Country"].isin(FULL_MEMBER_COUNTRIES)
    ].copy()
    rising_assoc = rising_assoc.reset_index(drop=True)
    rising_assoc["Assoc_Rank"] = rising_assoc.index + 1
    counts_assoc = rising_assoc["Country"].value_counts()

    with open("RISING_STARS_ASSOC_MEMBERS.md", "w") as f_assoc:
        f_assoc.write(
            "# 🌟 Rising Stars - ICC Associate & Affiliate Members\n\n"
        )
        f_assoc.write(
            "**Criteria:** Started career 2017 or later, currently active "
            "(2024-2026), fewer than 300 wickets, and representing a "
            "non-full ICC member nation.\n\n"
        )
        f_assoc.write(
            f"Total rising stars identified from associate/affiliate nations: "
            f"{len(rising_assoc)}.\n\n"
        )
        f_assoc.write("---\n\n")

        f_assoc.write("## Rising Stars (Associate & Affiliate Members)\n\n")
        f_assoc.write(
            "| Assoc Rank | Overall Rank | Player | Country | Span | Wickets | "
            "Avg | SR | Econ | Score |\n"
        )
        f_assoc.write(
            "|------------|-------------|--------|---------|------|---------|"
            "-----|-------|------|-------|\n"
        )

        for _, row in rising_assoc.iterrows():
            f_assoc.write(
                f"| {int(row['Assoc_Rank'])} | {int(row['Overall_Rank'])} | "
                f"**{row['Player']}** | {row['Country']} | {row['Span']} | "
                f"{row['Wickets']} | {row['Average']:.2f} | "
                f"{row['Strike_Rate']:.1f} | {row['Economy']:.2f} | "
                f"{row['Performance_Score']:.2f} |\n"
            )

        f_assoc.write("\n---\n\n")

        f_assoc.write("## 🌍 Country Distribution (Associate Members)\n\n")
        f_assoc.write("| Country | Count | Percentage |\n")
        f_assoc.write("|---------|-------|------------|\n")
        for country, count in counts_assoc.items():
            pct = (count / len(rising_assoc)) * 100 if len(rising_assoc) else 0.0
            f_assoc.write(f"| {country} | {count} | {pct:.1f}% |\n")

        f_assoc.write("\n---\n\n")

        f_assoc.write("## 📊 High-Level Analysis\n\n")
        f_assoc.write(
            "- **Breadth of talent**: Associate nations are producing genuine "
            "match-winners, with Uganda, Namibia, Nepal, UAE, and the USA "
            "among the most represented.\n"
        )
        f_assoc.write(
            "- **Efficiency leaders**: Several associate bowlers rank ahead of "
            "full-member counterparts in the combined table, led by "
            "**AR Ramjani** (UGA) and **H Ssenyondo** (UGA) who boast "
            "elite averages and strike rates.\n"
        )
        f_assoc.write(
            "- **Notable names**: **S Lamichhane** (NEP) is the standout with "
            "265 wickets; **MR Adair** (IRE) and **Junaid Siddique** (UAE) "
            "bring high-volume experience; **SN Netravalkar** (USA) impresses "
            "with economy and composure.\n\n"
        )

        f_assoc.write(
            f"Generated automatically from `bowling_overall_figures.csv` on "
            f"{today_str}\n"
        )

    # --- Top 100 all-time analysis (based on full dataset) ---
    df_all = build_full_bowling_df(csv_path)

    # Use same wickets threshold as interactive analysis for stability
    df_250 = df_all[df_all["Wickets"] >= 250].copy()
    df_250["Performance_Score"] = (
        df_250["Average"] * 0.35
        + df_250["Strike_Rate"] * 0.35
        + df_250["Economy"] * 10 * 0.30
    )

    df_top = df_250.sort_values("Performance_Score").reset_index(drop=True)
    df_top["Rank"] = df_top.index + 1

    top100 = df_top.head(100).copy()
    country_counts_top100 = top100["Country"].value_counts()

    # Active bowlers from full member countries (span ends 2024-2026)
    active_full = df_top[
        (df_top["Country"].isin(FULL_MEMBER_COUNTRIES))
        & (df_top["End_Year"] >= 2024)
    ].copy()
    active_full = active_full.sort_values("Performance_Score").reset_index(drop=True)
    active_full["Active_Rank"] = active_full.index + 1

    with open("top_30_bowlers.md", "w") as f3:
        f3.write("# 🏆 Top 100 Best Performing Bowlers of All Time\n\n")
        f3.write(
            "*Based on comprehensive efficiency metrics: Bowling Average, "
            "Strike Rate, and Economy Rate (lower score is better)*\n\n"
        )
        f3.write("---\n\n")

        # Complete rankings
        f3.write("## 📊 Complete Rankings (Top 100)\n\n")
        f3.write(
            "| Rank | Player | Country | Span | Matches | Wickets | Avg | SR | "
            "Econ | 5w | 10w | Score |\n"
        )
        f3.write(
            "|------|--------|---------|------|---------|---------|-----|-------|"
            "------|-------|-------|-------|\n"
        )

        for _, row in top100.iterrows():
            f3.write(
                f"| {int(row['Rank'])} | {row['Player']} | {row['Country']} | "
                f"{row['Span']} | {row['Matches']} | {row['Wickets']} | "
                f"{row['Average']:.2f} | {row['Strike_Rate']:.1f} | "
                f"{row['Economy']:.2f} | {row['Five_Wickets']} | "
                f"{row['Ten_Wickets']} | {row['Performance_Score']:.2f} |\n"
            )

        f3.write("\n---\n\n")

        # Country distribution
        f3.write("## 🌍 Country Distribution in Top 100\n\n")
        f3.write("| Country | Count | Percentage |\n")
        f3.write("|---------|-------|------------|\n")
        for country, count in country_counts_top100.items():
            pct = (count / len(top100)) * 100 if len(top100) else 0.0
            f3.write(f"| {country} | {count} | {pct:.1f}% |\n")

        f3.write("\n---\n\n")

        # Active full-member bowlers section
        f3.write("## 🔥 Top Active Bowlers (Full Member Countries)\n\n")
        f3.write(
            "Active = span ending 2024–2026; only bowlers from "
            "IND, AUS, PAK, NZ, SA, SL, WI, ENG, ZIM, BAN, AFG.\n\n"
        )
        f3.write(
            "| Active Rank | Overall Rank | Player | Country | Span | Matches | "
            "Wickets | Avg | SR | Econ | Score |\n"
        )
        f3.write(
            "|-------------|-------------|--------|---------|------|---------|"
            "---------|-----|-------|------|-------|\n"
        )

        for _, row in active_full.iterrows():
            f3.write(
                f"| {int(row['Active_Rank'])} | {int(row['Rank'])} | "
                f"**{row['Player']}** | {row['Country']} | {row['Span']} | "
                f"{row['Matches']} | {row['Wickets']} | "
                f"{row['Average']:.2f} | {row['Strike_Rate']:.1f} | "
                f"{row['Economy']:.2f} | {row['Performance_Score']:.2f} |\n"
            )

        f3.write("\n---\n\n")

        # Top 5 breakdown from overall top 100
        f3.write("## 📈 Top 5 Breakdown\n\n")
        for idx, (_, row) in enumerate(top100.head(5).iterrows(), 1):
            f3.write(f"### {idx}. {row['Player']} ({row['Country']})\n\n")
            f3.write(f"- **Career Span**: {row['Span']}\n")
            f3.write(f"- **Matches**: {row['Matches']}\n")
            f3.write(f"- **Total Wickets**: {row['Wickets']}\n")
            f3.write(
                f"- **Bowling Average**: {row['Average']:.2f} runs/wicket\n"
            )
            f3.write(
                f"- **Strike Rate**: {row['Strike_Rate']:.1f} balls/wicket\n"
            )
            f3.write(
                f"- **Economy Rate**: {row['Economy']:.2f} runs/over\n"
            )
            f3.write(
                f"- **Five-wicket hauls**: {row['Five_Wickets']}\n"
            )
            f3.write(
                f"- **Ten-wicket hauls**: {row['Ten_Wickets']}\n"
            )
            f3.write(
                f"- **Performance Score**: {row['Performance_Score']:.2f}\n\n"
            )


if __name__ == "__main__":
    main()

