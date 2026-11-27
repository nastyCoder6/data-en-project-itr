CREATE TABLE [gold].[FactAirQualityDaily] (
    [date_key]           INT             NOT NULL,
    [sensor_location_id] INT             NOT NULL,
    [parameter_name]     VARCHAR (25)    NOT NULL,
    [units]              VARCHAR (20)    NOT NULL,
    [part_of_day]        VARCHAR (15)    NOT NULL,
    [read_count]         INT             NOT NULL,
    [sum_value]          DECIMAL (15, 6) NOT NULL,
    [avg_value]          DECIMAL (12, 6) NOT NULL,
    [min_value]          DECIMAL (12, 6) NOT NULL,
    [max_value]          DECIMAL (12, 6) NOT NULL
);


GO

ALTER TABLE [gold].[FactAirQualityDaily]
    ADD CONSTRAINT [FK_FactAirQuality_date] FOREIGN KEY ([date_key]) REFERENCES [gold].[DimDate] ([date_key]) NOT ENFORCED;


GO

ALTER TABLE [gold].[FactAirQualityDaily]
    ADD CONSTRAINT [FK_FactAirQuality_loc] FOREIGN KEY ([sensor_location_id]) REFERENCES [gold].[DimZone] ([location_id]) NOT ENFORCED;


GO