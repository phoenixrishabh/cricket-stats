import pandas as pd

# I'll paste the comprehensive data here - this is a temporary script to parse it
# You can paste the full table data and I'll convert it to the proper format

# For now, let me show you the key rising stars from the data you provided:

rising_stars_data = """
Arshdeep Singh (IND)|2022-2026|99|96|2417|3081|152|5/37|5/37|20.26|7.64|15.9|2|0
PW Hasaranga (SL)|2017-2026|168|168|6031|5640|270|7/19|7/19|20.88|5.61|22.3|4|0
Haris Rauf (PAK)|2020-2025|149|147|4717|5451|231|5/18|5/18|23.59|6.93|20.4|2|0
Mohammed Siraj (IND)|2017-2026|112|150|9630|6530|232|6/15|9/190|28.14|4.06|41.5|6|0
L Ngidi (SA)|2017-2026|159|173|7338|6572|263|6/39|8/102|24.98|5.37|27.9|6|0
B Muzarabani (ZIM)|2017-2026|164|168|7753|6354|243|7/58|9/122|26.14|4.91|31.9|4|0
M Jansen (SA)|2021-2026|83|100|5632|4502|171|7/13|11/86|26.32|4.79|32.9|5|1
Mujeeb Ur Rahman (AFG)|2017-2026|141|140|5508|4513|189|5/20|5/20|23.87|4.91|29.1|2|0
JC Archer (ENG)|2019-2026|99|115|6509|4768|182|6/40|8/85|26.19|4.39|35.7|5|0
A Nortje (SA)|2019-2026|88|99|5040|4039|162|6/56|8/120|24.93|4.8|31.1|4|0
Naseem Shah (PAK)|2019-2026|91|102|5892|4720|152|5/31|6/85|31.05|4.8|38.7|3|0
AR Patel (IND)|2014-2026|180|182|7613|5633|226|6/38|11/70|24.92|4.43|33.6|5|1
M Theekshana (SL)|2021-2026|144|145|5126|4615|166|4/25|4/25|27.8|5.4|30.8|0|0
JNT Seales (WI)|2021-2026|64|86|5740|3972|142|6/18|9/106|27.97|4.15|40.4|4|0
Shoriful Islam (BAN)|2021-2025|111|118|4748|4180|147|4/21|5/56|28.43|5.28|32.2|0|0
R Ngarava (ZIM)|2017-2026|159|161|6049|5548|209|5/32|6/120|26.54|5.5|28.9|2|0
MR Adair (IRE)|2019-2026|161|165|5836|5938|238|5/39|8/95|24.94|6.1|24.5|1|0
Rizwan Butt (BHR)|2022-2026|92|91|1973|2238|139|6/9|6/9|16.1|6.8|14.1|4|0
BM Scholtz (NAM)|2019-2026|144|142|4983|3589|181|5/22|5/22|19.82|4.32|27.5|2|0
Abrar Ahmed (PAK)|2022-2026|62|70|4229|3065|126|7/114|11/234|24.32|4.34|33.5|2|1
G Motie (WI)|2021-2026|96|101|4369|3535|126|7/37|13/99|28.05|4.85|34.6|2|1
JA Duffy (NZ)|2020-2026|71|73|2824|2512|122|5/34|9/128|20.59|5.33|23.1|3|0
KA Jamieson (NZ)|2020-2026|69|85|5225|3468|135|6/48|11/117|25.68|3.98|38.7|5|1
"""

print("Rising Stars Analysis - Current Bowlers on Path to Greatness")
print("=" * 100)
print("\nCriteria: Started career 2017+, <300 wickets, still active (2024-2026)")
print("\nThese are the bowlers with exceptional stats despite being early in their careers:\n")

rows = []
for line in rising_stars_data.strip().split('\n'):
    if not line.strip():
        continue
    parts = line.split('|')

    player_info = parts[0]
    if '(' in player_info:
        name = player_info.split('(')[0].strip()
        countries = player_info.split('(')[1].rstrip(')').strip()
        country_list = countries.split('/')
        actual_countries = [c for c in country_list if c not in ['Asia', 'ICC', 'Afr', 'World']]
        country = actual_countries[0] if actual_countries else country_list[0]
    else:
        name = player_info.strip()
        country = 'Unknown'

    wickets = int(parts[5])
    avg = float(parts[9])
    sr = float(parts[11])
    econ = float(parts[10])

    # Calculate performance score
    perf_score = (avg * 0.35 + sr * 0.35 + econ * 10 * 0.30)

    rows.append({
        'Player': name,
        'Country': country,
        'Span': parts[1],
        'Wickets': wickets,
        'Avg': avg,
        'SR': sr,
        'Econ': econ,
        'Score': perf_score
    })

df = pd.DataFrame(rows)
df_sorted = df.sort_values('Score')

print(f"{'Rank':<6}{'Player':<30}{'Ctry':<6}{'Span':<12}{'Wkts':<6}{'Avg':<7}{'SR':<7}{'Econ':<7}{'Score':<8}")
print("-" * 100)

for idx, (_, row) in enumerate(df_sorted.iterrows(), 1):
    print(f"{idx:<6}{row['Player']:<30}{row['Country']:<6}{row['Span']:<12}{row['Wickets']:<6}{row['Avg']:<7.2f}{row['SR']:<7.1f}{row['Econ']:<7.2f}{row['Score']:<8.2f}")

print("\n" + "=" * 100)
print("\n🌟 TOP 5 FUTURE SUPERSTARS:")
print("-" * 100)

for idx, (_, row) in enumerate(df_sorted.head(5).iterrows(), 1):
    print(f"\n{idx}. {row['Player']} ({row['Country']}) - {row['Span']}")
    print(f"   Wickets: {row['Wickets']} | Avg: {row['Avg']:.2f} | SR: {row['SR']:.1f} | Econ: {row['Econ']:.2f}")
    print(f"   Performance Score: {row['Score']:.2f}")

    # Add commentary
    if row['SR'] < 25:
        print(f"   💥 Exceptional strike rate! Takes wickets every {row['SR']:.1f} balls")
    if row['Avg'] < 22:
        print(f"   🎯 Elite average - concedes only {row['Avg']:.2f} runs per wicket")
    if row['Wickets'] < 150:
        print(f"   🚀 Very early in career - huge potential ahead!")
