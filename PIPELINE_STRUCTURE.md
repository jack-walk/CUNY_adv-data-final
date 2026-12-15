# Pipeline Data Flow Structure

## Clean Data Pipeline Architecture

```
RAW DATA
├── data/import/showtimes_raw/
│   └── {DATE}/{CHAIN}/{FILES}
│       ├── alamo/all-venues.json (JSON API)
│       ├── alamo/{location}/*.html (HTML files)
│       ├── amc/*.txt (Theater data)
│       └── regal/*.txt (Theater data)
│       
└── data/import/showtimes/
    └── alamo_open_caption_manual.json
              ↓
        [SCRAPER NOTEBOOKS]
        ├── alamo_json.ipynb
        ├── alamo_html.ipynb
        ├── amc.ipynb
        └── regal.ipynb
              ↓
PROCESSED DATA
└── data/export/showtimes/
    ├── alamo/
    │   ├── alamo_html.csv (639 rows)
    │   ├── alamo_json.csv (1,803 rows)
    │   └── alamo.csv (combined, 1,803 rows)
    ├── amc/
    │   └── amc.csv (13,444 rows)
    └── regal/
        └── regal.csv (12,654 rows)
              ↓
        [COUNT NOTEBOOKS]
        ├── count-alamo.ipynb
        ├── count-amc.ipynb
        └── count-regal.ipynb
              ↓
AGGREGATED DATA
└── data/export/count/
    ├── count-alamo/
    │   ├── week1_2026-11-20_to_2026-11-26.csv
    │   ├── week2_2026-11-27_to_2026-12-03.csv
    │   ├── week3_2026-12-04_to_2026-12-10.csv
    │   └── all_weeks_combined.csv (193 rows)
    ├── count-amc/
    │   ├── week1_2026-11-20_to_2026-11-26.csv
    │   ├── week2_2026-11-27_to_2026-12-03.csv
    │   ├── week3_2026-12-04_to_2026-12-10.csv
    │   └── all_weeks_combined.csv (569 rows)
    └── count-regal/
        ├── week1_2026-11-20_to_2026-11-26.csv
        ├── week2_2026-11-27_to_2026-12-03.csv
        ├── week3_2026-12-04_to_2026-12-10.csv
        └── all_weeks_combined.csv (518 rows)
```

## Key Principles

✅ **No Intermediate Subdirectories**: 
- Scraper notebooks write directly to `data/export/showtimes/{chain}/`
- No `data/export/scrapers/` folder (removed)
- No `alamo-split` subdirectory (consolidated)

✅ **Clear Data Flow**:
- Raw files → Scraper notebooks → Export CSVs → Count notebooks → Aggregated results

✅ **Consistent Path Pattern**:
- Scrapers: `data/export/showtimes/{chain}/{chain}.csv`
- Count notebooks: Read from `data/export/showtimes/{chain}/{chain}.csv`
- Aggregations: Write to `data/export/count/count-{chain}/`

## Notebook Configurations

| Notebook | Input Path | Output Path | Notes |
|----------|-----------|-------------|-------|
| alamo_json.ipynb | showtimes_raw/ | showtimes/alamo/alamo_json.csv | JSON API data (11-25 onwards) |
| alamo_html.ipynb | showtimes_raw/ | showtimes/alamo/alamo_html.csv | HTML files (11-20 to 11-24) |
| alamo_combined.ipynb | showtimes/alamo/ | showtimes/alamo/alamo.csv | Merges HTML + JSON |
| amc.ipynb | showtimes_raw/ | showtimes/amc/amc.csv | Parses TXT files |
| regal.ipynb | showtimes_raw/ | showtimes/regal/regal.csv | Parses TXT files |
| count-alamo.ipynb | showtimes/alamo/alamo.csv | count/count-alamo/ | Weekly aggregation |
| count-amc.ipynb | showtimes/amc/amc.csv | count/count-amc/ | Weekly aggregation |
| count-regal.ipynb | showtimes/regal/regal.csv | count/count-regal/ | Weekly aggregation |

## Total Records

- **Alamo**: 1,803 showtimes (660 unique after deduplication)
- **AMC**: 13,444 showtimes
- **Regal**: 12,654 showtimes
- **Grand Total**: 27,901 showtimes (10.8% with open captions)

---
**Last Updated**: December 15, 2026  
**Status**: ✅ All paths consolidated and verified
