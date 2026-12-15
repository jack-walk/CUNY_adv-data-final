# Open Caption Analysis - Data Processing Pipeline

This directory contains the complete pipeline for collecting, transforming, and visualizing open caption showtime data across three major theater chains (AMC, Regal, and Alamo Drafthouse).

## Process Overview

The workflow consists of four main stages:

### 1. Data Collection (Scrapers)
**Directory:** `scrapers/`

We collected showtime data from three theater chains using different methods:

- **Alamo Drafthouse** (`scrapers/alamo/`)
  - `alamo_json.ipynb` - Pulls data directly from Alamo's public API endpoint
  - `alamo_html.ipynb` - Scrapes HTML from Alamo's website for backup/validation
  - `alamo_combined.ipynb` - Merges and reconciles data from both sources

- **AMC Cinemas** (`scrapers/amc/`)
  - `amc.ipynb` - Manual daily scraping of AMC website
  - Data was collected manually every day during the study period

- **Regal Cinemas** (`scrapers/regal/`)
  - `regal.ipynb` - Manual daily scraping of Regal website
  - Data was collected manually every day during the study period

**Output:** Complete showtime sheets saved to `../data/import/showtimes/{alamo,amc,regal}/`

### 2. Showtime Data Extraction
**Directory:** `../data/import/showtimes/`

This directory contains the raw extracted showtime data organized by theater chain:

- `alamo/` - Alamo Drafthouse showtimes
  - `alamo.csv` - Full combined showtime data
  - `alamo-split/` - Split data by source (json and html)
  
- `amc/` - AMC Cinemas showtimes
  - `amc.csv` - Full showtime data
  
- `regal/` - Regal Cinemas showtimes
  - `regal.csv` - Full showtime data

### 3. Data Transformation (Count Scrapers)
**Directory:** `count/`

We transformed the raw showtime sheets into count data tracking how many open caption showings were available each day:

- `count-alamo.ipynb` - Processes Alamo showtime data to count open caption showings
- `count-amc.ipynb` - Processes AMC showtime data to count open caption showings
- `count-regal.ipynb` - Processes Regal showtime data to count open caption showings

**Output:** Count sheets saved to `../data/export/count/{count-alamo,count-amc,count-regal}/` with weekly and combined totals

### 4. Visualization
**Manual Step:** Datawrapper

The final count data was loaded into Datawrapper charts for public visualization. The count values were manually transferred or connected to external Datawrapper dashboards for analysis and presentation.

## Data Flow Diagram

```
Alamo API          AMC Website        Regal Website
     ↓                   ↓                   ↓
Scrapers (alamo_json) Scrapers (amc)  Scrapers (regal)
     ↓                   ↓                   ↓
Showtime CSV Files ← ← ←
     ↓
Count Scripts (count-alamo/amc/regal)
     ↓
Count CSV Files
     ↓
Datawrapper Charts (Manual Upload)
```

## Running the Pipeline

1. **Collect Data:** Run the scraper notebooks to gather the latest showtime data
2. **Extract:** Data is automatically saved to the showtimes directory
3. **Transform:** Run the count notebooks to convert showtimes into daily counts
4. **Visualize:** Upload count data to Datawrapper charts

## Notes

- All manual scraping was performed daily during the study period
- Alamo data primarily comes from their public JSON API for consistency
- Count scripts aggregate showings by day to track trends over time
- Final visualizations track open caption availability across the three chains
