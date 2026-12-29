# Google Sheet copies

CSV copies of avi's "CNC Machine Parts" Google Sheet, one file per tab. The values are copied; colours, merged cells and column widths exist only in the sheet.

| Sheet tab | File |
| --- | --- |
| Parts & Specs | [parts-and-specs.csv](parts-and-specs.csv) |
| Pinouts & Wiring X-axis | [wiring-x-axis.csv](wiring-x-axis.csv) |
| Pinouts & Wiring Y-axis | [wiring-y-axis.csv](wiring-y-axis.csv) |
| Pinouts & Wiring Z-axis | [wiring-z-axis.csv](wiring-z-axis.csv) |
| Pinouts & Wiring Spindle | [wiring-spindle.csv](wiring-spindle.csv) |
| Pinouts & Wiring Rivet-Gun | [wiring-rivet-gun.csv](wiring-rivet-gun.csv) |
| Pinout & Wiring Indicators | [wiring-indicators.csv](wiring-indicators.csv) |

Rows and columns match the sheet exactly: CSV record 5, field 3 is cell C5. Keep the empty first rows and the empty first column. Some cells in Parts & Specs contain line breaks, so count CSV records, not text lines.

## How syncing works

Nothing syncs by itself. Claude does it, through the Google Sheets connector, when avi asks for a change or says "pull the sheet". Editing a CSV directly on GitHub does not change the sheet.

**Changing something here**

1. Read the live tab and compare it with the CSV. If they differ, show avi the difference before going on.
2. Write only the changed cells to the sheet. In a merged block, the value belongs in the top-left cell.
3. Read the cells back, then make the same change in the CSV.
4. Update the docs pages it affects, and commit it all together.

**Pulling changes made in the sheet**

1. Read every tab and compare it with its CSV.
2. Update the CSV files, tell avi what changed, and update the docs pages it affects. Parts & Specs feeds [parts.md](../parts.md), and the wiring tabs feed [wiring.md](../wiring.md).

**Notes for writing**

- The connector reads input as if it were typed into the sheet. Put `'` before text that could be taken for a number, date or formula, such as `+`.
- This repository is public, so the sheet link is not stored here. Ask avi for it if it is not in the conversation.
