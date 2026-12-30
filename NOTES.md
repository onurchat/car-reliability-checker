# Project notes: Car Reliability Checker

Read this first in every new chat. Update "Status" and "Next steps" at the end of each session.

Last updated: 30 December 2026

## Goal

A web app that helps used-car buyers in the Netherlands see which defects a car model most often has at its APK inspection, compared with similar cars.

- Existing apps look up a single licence plate. This app compares models.
- It is a solo portfolio project for summer 2027 internship applications.
- Target: a solid first version by mid-February 2027.
- Version 1 covers 5 models. Later versions add more, up to every model with enough cars for a reliable rate.

## How I work

- I'm a second-year CSE student and want to understand every line of code.
- Give a hint first, and full code only when I ask.
- I write the database tables and main queries myself.
- I commit and push myself.

## Setup

- Windows 11, VS Code, Git, Python 3.14 in `.venv`
- Claude Code in the VS Code terminal: manual mode, Learning style
- Repo: https://github.com/onurchat/car-reliability-checker
- Run a script: `python fetch_cars.py`, with `(.venv)` showing in the terminal

## Data (RDW Open Data, no API key needed)

Base address: `https://opendata.rdw.nl/resource/<id>.json`

| Dataset               | Id          | Fields I need                                                                                            |
| --------------------- | ----------- | -------------------------------------------------------------------------------------------------------- |
| Cars                  | `m9d7-ebf2` | `kenteken`, `merk`, `handelsbenaming`, `datum_eerste_toelating`                                          |
| Defects found per car | `a34c-vvps` | `kenteken`, `gebrek_identificatie`, `meld_datum_door_keuringsinstantie`, `aantal_gebreken_geconstateerd` |
| Defect descriptions   | `hx2c-gt7k` | `gebrek_identificatie`, `gebrek_omschrijving` (Dutch)                                                    |

- Cars and defects join on `kenteken`.
- Defects and descriptions join on `gebrek_identificatie`.
- Dates are text in the form `YYYYMMDD`, for example `20030212`.
- Plates are in capitals without dashes, for example `01NRXT`.

### Things to remember

- One row is one type of defect, not one inspection. Plate `01NRXT` has 8 rows from 3 dates.
- A car with no rows may simply have no recorded defects.
- The API returns at most 1000 rows by default, without a warning. Set `$limit` higher and check the row count. The descriptions dataset has 1003 rows.
- `$where` is part of the URL, so all plates don't fit in one request. That is why I send them in batches.

## Decisions

| Decision                              | Why                                                  |
| ------------------------------------- | ---------------------------------------------------- |
| Start with 5 popular models           | Keeps the first version small                        |
| Yaris, Polo, Corsa, Fiesta and Clio   | Similar small hatchbacks, so easier to compare       |
| PostgreSQL for storage                | Fits the databases course, and is common in industry |
| Separate scripts for cars and defects | Easier to test. Can be combined later                |

### Names per model

| Model | `merk`    | Names I keep                                  | Names I leave out, and why                                                                        |
| ----- | ------    | ------------                                  | --------------------------                                                                        |
| Yaris | TOYOTA    | TOYOTA YARIS, YARIS, TOYOTA YARIS HYBRID      | TOYOTA YARIS CROSS, TOYOTA YARIS VERSO because different car size                                 |
| Polo  | VOLKSWAGEN| POLO                                          |  ID. POLO 155KW, POLO 44 KW  because different model                                              |
| Corsa | OPEL      | CORSA, CORSA-E, CORSA-C, CORSA-B              |  CORSA X1.4SZ, CORSA 1.2 S because too few cars                                                   |
| Fiesta| FORD      | FIESTA                                        |  FIESTA 1100 L, FIESTA 1.25I   because too few cars                                               |
| Clio  | RENAULT   | CLIO, CLIO E-TECH HYBRID, CLIO (E-TECH HYBRID)| CLIO 16V, CLIO RL   because too few cars                                                          |


## Status

- [x] Repo, README, `.gitignore` and `CLAUDE.md`
- [x] `check_names.py` counts the cars per `handelsbenaming` for one model
- [x] `fetch_cars.py` downloads all Yaris cars (plate, date and name) and saves them to `data/yaris_cars.csv` (206,436 cars on 25 December 2026). `data/` is in `.gitignore`
- [x] `fetch_defects.py` prints the defect codes for one plate
- [x] `fetch_descriptions.py` downloads all descriptions once and prints the date and description for all 8 defects of `01NRXT`
- [x] `fetch_model_defects.py` reads the plates from the CSV and fetches the defects in batches of 300. Tested with 3 batches: 2602 rows in 1.6 seconds. Nothing is saved yet

## Next steps

1. Download data for the 5 models, starting with the Yaris:
   - In `fetch_model_defects.py`, write each batch to `data/yaris_defects.csv` as it arrives, so a failed request doesn't lose the earlier batches. Test with 3 batches first: the file should have 2603 lines (2602 rows plus the header).
   - Run it for all plates (689 requests, estimated 6 to 7 minutes and very roughly 600,000 rows).
   - Do the same for the other 4 models.
2. Install PostgreSQL, design the tables and load the data.
3. Write the query for the top 5 defects by model and age.
4. Show the result on a simple web page.
5. Later: comparison page, tests, live link, ML model that predicts likely defects.

## Open questions

- How far back does the defects data go? The earliest date seen so far is January 2024.
- How do I compare models fairly when some are older or more common than others?
