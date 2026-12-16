import os

ENTRY = """Kitchen Mahogany Teakwood — original inspired-by recipe, not the proprietary formula.
One 75mm, 240ml jar, 216g fill: 200g soy container wax + 16g fragrance (8% load): 6g rich mahogany, 5g black teakwood, 3g dark oak, 2g frosted lavender. Woods lead; lavender is only the cool lift — a dry, woodsy reset after cooking. One CD-12 cotton wick (~1g, for 70-80mm jars), scale, thermometer.
1. Stick wick to jar centre; hold upright.
2. Melt wax in a jug in a water bath to 82C/180F, never over direct flame.
3. Off heat at 74C/165F, add all 16g fragrance; stir slowly 2 minutes to bind it without bubbles.
4. Pour slowly at 57C/135F, tap jar to release air, cool undisturbed 24 hours; top up only if a sinkhole forms.
5. Cure lidded 10-14 days — soy needs it for full scent throw.
Safety: trim wick to 5mm each burn, max 4 hours, never unattended, away from drafts/flammables, stop at 13mm wax left. Test first: melt pool should reach the edge in 3-4 hours, else size wick up.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
