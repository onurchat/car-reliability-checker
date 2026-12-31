# Project notes: Car Reliability Checker

Read this first in every new chat. Update "Status" and "Next steps" at the end of each session.

Last updated: 31 December 2026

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
- The defects data for the 5 models starts on 2 January 2024, so there are about 3 years of history.
- 337 of the 1,009,357 cars have no first registration date, so their age is unknown. In the CSV the date is an empty string, which has to become `NULL` in PostgreSQL.
- 17,977 defect rows are exact copies of another row. Possibly two inspections on the same day, not checked yet. Don't delete them before finding out why.
- The share of cars with a defect row is not a defect rate. The dataset doesn't show cars that were inspected without defects.
- The CSV files don't contain the model. It is only in the filename.

## Decisions

| Decision                              | Why                                                  |
| ------------------------------------- | ---------------------------------------------------- |
| Start with 5 popular models           | Keeps the first version small                        |
| Yaris, Polo, Corsa, Fiesta and Clio   | Similar small hatchbacks, so easier to compare       |
| PostgreSQL for storage                | Fits the databases course, and is common in industry |
| Separate scripts for cars and defects | Easier to test. Can be combined later                |
| Download ahead, refresh on a schedule | The website only reads my database, so pages are fast and work when RDW is down. By hand for version 1, automated later |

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
- [x] `fetch_cars.py` downloads all cars of one model (plate, date and name) and saves them to `data/<model>_cars.csv`. Set `brand`, `model_names` and `file_name` at the top. `data/` is in `.gitignore`
- [x] `fetch_defects.py` prints the defect codes for one plate
- [x] `fetch_descriptions.py` downloads all descriptions once and prints the date and description for all 8 defects of `01NRXT`
- [x] `fetch_model_defects.py` reads the plates from the cars CSV, fetches the defects in batches of 300 and saves each batch to `data/<model>_defects.csv`. Set `model` at the top. Takes 4 to 7 minutes per model
- [x] Downloaded cars and defects for all 5 models on 31 December 2026, and checked the files:

| Model  | Cars      | Defect rows |
| ------ | --------- | ----------- |
| Yaris  | 206,505   | 392,338     |
| Polo   | 287,866   | 720,278     |
| Corsa  | 182,358   | 479,999     |
| Fiesta | 165,438   | 417,818     |
| Clio   | 167,190   | 406,681     |
| Total  | 1,009,357 | 2,417,114   |

## Next steps

1. Design the tables on paper: cars, defects found and defect descriptions.
   - Which column or columns identify exactly one row in each table? Defects is the hard one, because of the repeated rows.
   - Find out why those rows repeat.
   - The cars table needs a model column.
2. Install PostgreSQL, create the tables and load the data. The descriptions aren't saved to a file yet.
3. Write the query for the top 5 defects by model and age.
4. Show the result on a simple web page.
5. Later: comparison page, tests, live link, scheduled data refresh, ML model that predicts likely defects.

## Open questions

- How do I compare models fairly when some are older or more common than others?
- Can I find out how many cars were inspected, including those without defects? I need that for a real defect rate.
