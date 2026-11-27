CREATE TABLE [gold].[FactTaxiDaily] (
    [date_key]           INT             NOT NULL,
    [pickup_location_id] INT             NOT NULL,
    [passenger_count]    INT             NOT NULL,
    [trip_count]         INT             NOT NULL,
    [total_amount]       DECIMAL (10, 2) NOT NULL,
    [part_of_day]        VARCHAR (15)    NOT NULL,
    [trip_distance]      DECIMAL (10, 2) NOT NULL
);


GO

ALTER TABLE [gold].[FactTaxiDaily]
    ADD CONSTRAINT [FK_FactTaxi_date] FOREIGN KEY ([date_key]) REFERENCES [gold].[DimDate] ([date_key]) NOT ENFORCED;


GO

ALTER TABLE [gold].[FactTaxiDaily]
    ADD CONSTRAINT [FK_FactTaxi_loc] FOREIGN KEY ([pickup_location_id]) REFERENCES [gold].[DimZone] ([location_id]) NOT ENFORCED;


GO