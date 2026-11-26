CREATE TABLE [gold].[DimGDP] (
    [date_year]    INT         NOT NULL,
    [country_code] VARCHAR (3) NOT NULL,
    [gdp_usd]      BIGINT      NOT NULL
);


GO

ALTER TABLE [gold].[DimGDP]
    ADD CONSTRAINT [PK_DimGDP] PRIMARY KEY NONCLUSTERED ([date_year] ASC) NOT ENFORCED;


GO