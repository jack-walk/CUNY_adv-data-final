# CUNY Open Caption Analysis Pipeline - Status Report

## ✅ Pipeline Complete and Operational

All scraper and count notebooks have been successfully updated to use the new repository structure and are producing valid output.

## Data Flow

```
data/import/showtimes_raw/
    ├── 2026-11-20 through 2026-12-13/
    │   ├── alamo/
    │   │   ├── all-venues.json (JSON API data)
    │   │   ├── downtown-brooklyn/ (HTML files)
    │   │   ├── lower-manhattan/ (HTML files)
    │   │   └── staten-island/ (HTML files)
    │   ├── amc/
    │   │   └── *.txt (Theater showtime files)
    │   └── regal/
    │       └── *.txt (Theater showtime files)
    └── alamo_open_caption_manual.json (Manual OC data for 11-20, 11-21)
            ↓
       [SCRAPER NOTEBOOKS]
            ↓
data/export/showtimes/
    ├── alamo/
    │   └── alamo-split/
    │       └── alamo_json.csv (2,441 showtimes)
    ├── amc/
    │   └── amc.csv (13,444 showtimes)
    └── regal/
        └── regal.csv (12,654 showtimes)
            ↓
       [COUNT NOTEBOOKS]
            ↓
data/export/count/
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

## Notebooks Status

### ✅ Scraper Notebooks (Converting raw data → CSV)

| Notebook | Location | Status | Input | Output | Records |
|----------|----------|--------|-------|--------|---------|
| alamo_json.ipynb | notebooks/scrapers/alamo/ | ✅ Working | JSON API files (11-25 to 12-13) | alamo_json.csv | 2,441 |
| alamo_html.ipynb | notebooks/scrapers/alamo/ | ✅ Working | HTML files (11-20 to 11-24) | alamo_json.csv (merged) | 639 |
| amc.ipynb | notebooks/scrapers/amc/ | ✅ Working | Theater TXT files | amc.csv | 13,444 |
| regal.ipynb | notebooks/scrapers/regal/ | ✅ Working | Theater TXT files | regal.csv | 12,654 |

### ✅ Count Notebooks (Aggregating by week)

| Notebook | Location | Status | Input | Output | Formats |
|----------|----------|--------|-------|--------|---------|
| count-alamo.ipynb | notebooks/count/ | ✅ Working | alamo_json.csv | Weekly + combined CSV | 4 files |
| count-amc.ipynb | notebooks/count/ | ✅ Working | amc.csv | Weekly + combined CSV | 4 files |
| count-regal.ipynb | notebooks/count/ | ✅ Working | regal.csv | Weekly + combined CSV | 4 files |

## Key Fixes Applied

### Path Updates
All notebooks updated from:
```python
# OLD (broken)
BASE_DIR = repo_root / "data/import/showtimes/open_caption_data"
```

To:
```python
# NEW (working)
BASE_DIR = repo_root / "data/import/showtimes_raw"
```

### Repository Root Detection
Updated path detection pattern across all notebooks:
```python
repo_root = next(parent for parent in (Path.cwd(), *Path.cwd().parents) 
                 if (parent / 'data').is_dir() and (parent / 'notebooks').is_dir())
```

### Missing Dependencies
- Installed `beautifulsoup4` for Alamo HTML parsing

### Additional Path Fixes
- Updated Alamo HTML summary cell to reference `showtimes_raw` for manual OC data
- Fixed repository root detection in merge/export cells (changed from 'scripts' to 'notebooks')

## Data Summary

**Total Showtimes Extracted:**
- Alamo: 2,441 (639 with open captions = 26.2%)
- AMC: 13,444 (1,358 with open captions = 10.1%)
- Regal: 12,654 (1,089 with open captions = 8.6%)
- **Grand Total: 28,539 showtimes** (3,086 with open captions = 10.8%)

**Date Coverage:**
- Raw data: November 20 - December 13, 2026 (24 days)
- JSON data (Alamo): November 25 - December 13, 2026 (19 days)
- HTML data (Alamo): November 20 - November 24, 2026 (5 days)

## Next Steps

The full pipeline is now operational and ready for:
1. Analysis of open caption availability patterns
2. Weekly trend analysis (provided by count notebooks)
3. Theater-level comparisons
4. Film-level open caption availability statistics

All raw data is preserved in `data/import/showtimes_raw/` for future reference or re-processing.

---
**Status Updated:** December 15, 2026  
**Last Modified:** Scraper path fixes and full pipeline execution
