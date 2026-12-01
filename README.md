
# NYC Analysis

## Project Overview

This project aims to build a unified data platform using Microsoft Fabric, integrating mobility, environmental and macroeconomic datasets into a single analytical environment.

The platform is designed to combine NYC Taxi trip data, air quality measurements from OpenAQ, and macroeconomic indicators from the World Bank and European Central Bank (ECB). The goal is to create a structured, scalable data architecture that enables cross-domain analysis using consistent and reliable datasets.

## Data Sources

- **NYC Taxi & Limousine Commission (TLC)** – taxi trip data
- **OpenAQ** – air quality measurements
- **World Bank** – GDP indicators
- **European Central Bank (ECB)** – foreign exchange rates

## Architecture

The project follows a Medallion Architecture approach, consisting of three layers:

- **Bronze – Raw Data:** ingestion of source data into the Lakehouse, preserving the original data for downstream processing.
- **Silver – Cleaned Data:** data cleaning, standardisation, deduplication and preparation for analytical use.
- **Gold – Analytical Data:** integration of processed datasets into a Warehouse model designed for analytical queries.

### Data Flow

Source Systems → Bronze Lakehouse → Silver Lakehouse → Gold Warehouse

### Planned Gold Layer Model

The analytical Warehouse is designed around dimension and fact tables:

**Dimensions**
- `DimDate`
- `DimZone`
- `DimFx`
- `DimGDP`

**Fact Tables**
- `FactAirQualityDaily`
- `FactTaxiDaily`

The model is intended to support analysis of mobility patterns, air quality and macroeconomic indicators across different time periods and geographical contexts.

## Project Status

This project is currently under development. The architecture and data model are being defined and implemented incrementally. Not all components of the planned pipeline are currently operational.

## Technologies

- Microsoft Fabric
- Lakehouse
- Data Warehouse
- SQL
- PySpark
- Fabric Data Pipelines
