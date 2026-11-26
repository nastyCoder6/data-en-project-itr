CREATE TABLE [gold].[DimFx] (
    [date_key]       INT            NOT NULL,
    [quote_currency] VARCHAR (3)    NOT NULL,
    [base_currency]  VARCHAR (3)    NOT NULL,
    [rate_currency]  DECIMAL (6, 4) NOT NULL
);


GO

ALTER TABLE [gold].[DimFx]
    ADD CONSTRAINT [PK_DimFX] PRIMARY KEY NONCLUSTERED ([date_key] ASC) NOT ENFORCED;


GO