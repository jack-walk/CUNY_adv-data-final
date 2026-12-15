# Final project: Open caption analysis

This repository is my final project for Advanced Python with Lylla Younes.

## Project summary

In 2021, the New York City Council passed a law requiring movie theaters to provide captions on a certain number of film screenings per week.

To determine whether theaters are complying with the law, I scraped their showtime data each morning for three weeks from Nov. 20 to Dec. 11. (These are three weeks on a Friday to Thursday span, which matches when theaters rotate their screenings.)

The process involves five main steps: (1) saved showtime data into JSON and TXT files locally; (2) scraped showtime data from those JSON and TXT files into CSV files; (3) count entries in CSV files to determine legal requirements and whether they're being met; store as a new CSV; (4) export count summary CSV into Datawrapper and make a visualization.

### Step 1: Collect showtime data

Every morning before 9 a.m. from Nov. 20 to Dec. 11, I pulled showtime data from all 27 New York City theaters operated by Alamo, AMC and Regal.

For Alamo, this involved pulling a JSON stored as a public showtime API into my repository. (However, I did not find this API until a few days into my analysis, so for the first few days we used separate HTML files and an HTML scraper.)

For AMC and Regal, scraper blockers meant I just copy and pasted data into TXT files.

### Step 2: Extract showtime data

Once I had these raw files, I extracted their showtime data into new CSV files with every single film screening at every single location. For the Alamo files, this was done using Python. For the AMC and Regal files, this was done using a mix of Regex and Python.

The noteooks are:

- **Alamo Drafthouse** (`scrapers/alamo/`)
  - `alamo_json.ipynb` - Scrapes JSON website data
  - `alamo_html.ipynb` - Scrapes HTML website data
  - `alamo_combined.ipynb` - Merges JSON and HTML data

- **AMC Cinemas** (`scrapers/amc/`)
  - `amc.ipynb` - Scrapes AMC TXT files

- **Regal Cinemas** (`scrapers/regal/`)
  - `regal.ipynb` - Scrapes Regal TXT files

The CSV files are:

- `alamo/` - Alamo Drafthouse showtimes
  - `alamo.csv` - All Alamo Drafthouse showtimes
  - `alamo-split/` - Separate HTML and JSON files
  
- `amc/` - AMC Cinemas showtimes
  - `amc.csv` - All AMC showtimes
  
- `regal/` - Regal Cinemas showtimes
  - `regal.csv` - All Regal showtimes

### Step 3: Count showtimes per theater with and without captions

We then counted how many times each film title was shown at each distinct theater in each one-week span. We also calculated how many of those screenings would be required to have captions under city law (ranging from 0-4, per the law).

- `count-alamo.ipynb` - Count total Alamo showtimes, total with captions required, total with captions shown
- `count-amc.ipynb` - Count total AMC showtimes, total with captions required, total with captions shown
- `count-regal.ipynb` - Count total Regal showtimes, total with captions required, total with captions shown

**Output:** Count sheets saved to `../data/export/count/{count-alamo,count-amc,count-regal}/` with weekly and combined totals

### Step 4: Load into DataWrapper

Using the count figures for each theater, I was able to obtain summary data of how many screenings total each chain had, how many should have had captions, and how many actually did. I used these figures on a group bar chart visualization to demonstrate disparities in adherence.

## Findings

All three companies came up short each week we observed them.

## Additional work

I am submitting a version of this project that also involves reporting on the city's Deaf community and how its members relate to the city's movie theaters as my capstone project for the graduate program.