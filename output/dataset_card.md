# Dataset Card: NOAA Storm Events Database

**Adopt with conditions.** The NOAA Storm Events Database is an ideal, public domain tabular dataset for predicting property damage from storms, backed by comprehensive schema and event documentation, but it is adopted with the condition that the team implements robust data cleaning and preprocessing pipelines to handle historical reporting inconsistencies and parses property damage alphanumeric multipliers correctly.

## What the Data Contains

* **Overview & Schema Summary:** Contains official records of weather events and significant meteorological phenomena across the United States (tropical systems, severe thunderstorms, winter weather, floods, and other natural hazards), including event occurrences, locations, fatalities, injuries, and property/crop damage. Schema documentation, column definitions, data types, and units of measurement are available via the NOAA Storm Data Preparation documentation and README files. Property damage amounts are provided in alphanumeric format (e.g., K for thousands, M for millions), requiring parsing into numeric values.
* **Column Name Audit Results:** All tested column names failed the team's naming convention because they are not all lowercase:
  * `BEGIN_DATE_TIME`, `END_DATE_TIME`, `EVENT_ID`, `EPISODE_ID`, `STATE`, `STATE_FIPS`, `YEAR`, `MONTH_NAME`, `EVENT_TYPE`, `CZ_TYPE`, `CZ_FIPS`, `CZ_NAME`, `WFO`, `BEGIN_LAT`, `BEGIN_LON`, `END_LAT`, `END_LON`, `EPISODE_NARRATIVE`, `EVENT_NARRATIVE`, `DAMAGE_PROPERTY`, `DAMAGE_CROPS`, `INJURIES_DIRECT`, `INJURIES_INDIRECT`, `DEATHS_DIRECT`, `DEATHS_INDIRECT`, `SOURCE`, `MAGNITUDE`, `MAGNITUDE_TYPE`, `FLOOD_CAUSE`, `CATEGORY`, `TOR_F_SCALE`, `TOR_LENGTH`, `TOR_WIDTH`, `TOR_OTHER_WFO`, `TOR_OTHER_CZ_STATE`, `TOR_OTHER_CZ_FIPS`, `BEGIN_RANGE`, `BEGIN_AZIMUTH`, `END_RANGE`, `END_AZIMUTH`, `BEGIN_LOCATION`, `END_LOCATION`, `DATA_SOURCE`: must be all lowercase.
* **Temporal Coverage & Update Frequency:** Temporal coverage spans from January 1950 to present (with all event types officially standardized starting in January 1996). Update frequency is monthly, with data typically added or updated on a monthly release schedule by the NCEI.
* **Missing Value Encodings & Data Collection Biases:** Missing value encodings and known data collection biases (e.g., population-bias where populated areas record more events, changes in reporting practices over decades) are detailed in the official NOAA Storm Data documentation. Exact unexpressed missingness percentages exceeding 30% across all historical subsets or specific target variables are Not documented in the source.
* **Personally Identifiable Information (PII):** Not documented in the source as containing PII (records contain aggregate event data, locations, narratives, and casualty counts without individual personal identifiers).

## Licence and Access

* **Licensing Terms & Redistribution Rights:** As a product of the United States Federal Government (NOAA/NWS), data produced by NOAA are generally in the public domain and free to use, reproduce, and distribute without copyright restrictions, subject to standard U.S. Government works terms. Redistribution and use for research/academic modeling are fully permitted.
* **Explicit License File:** Not documented in the source (relies on standard U.S. government public domain status rather than a formal open-source license file).

## Blocking Issues and Open Risks

* **Column Naming Convention Non-Compliance:** All column names are in uppercase and violate the team's naming convention requiring all lowercase names, requiring a renaming/normalization step prior to analysis.
* **Historical Reporting Inconsistencies:** Pre-1996 data exhibits varying levels of recorded event types and reporting practices, which introduces data collection biases and requires filtering or careful feature engineering for predictive modeling.
* **Alphanumeric Property Damage Parsing:** Property damage values (`DAMAGE_PROPERTY`) are stored in alphanumeric format with scale multipliers (e.g., K, M), requiring custom parsing logic to convert them into numeric target variables.
* **Absence of Explicit License & Missingness Metrics:** An explicit formal open-source license file and exact unexpressed missingness percentages exceeding 30% across historical subsets are Not documented in the source.