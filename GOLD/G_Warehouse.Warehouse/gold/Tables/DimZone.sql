CREATE TABLE [gold].[DimZone] (
    [location_id] INT          NOT NULL,
    [borough]     VARCHAR (30) NOT NULL,
    [zone]        VARCHAR (80) NOT NULL,
    [zone_group]  VARCHAR (20) NOT NULL
);


GO

ALTER TABLE [gold].[DimZone]
    ADD CONSTRAINT [PK_DimZone] PRIMARY KEY NONCLUSTERED ([location_id] ASC) NOT ENFORCED;


GO