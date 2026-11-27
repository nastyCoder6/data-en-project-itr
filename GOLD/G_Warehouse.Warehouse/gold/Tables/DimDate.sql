CREATE TABLE [gold].[DimDate] (
    [date_key]     INT          NOT NULL,
    [full_date]    DATE         NOT NULL,
    [year_num]     SMALLINT     NOT NULL,
    [month_num]    SMALLINT     NOT NULL,
    [month_day]    SMALLINT     NOT NULL,
    [month_name]   VARCHAR (10) NOT NULL,
    [day_name]     VARCHAR (10) NOT NULL,
    [day_of_week]  SMALLINT     NOT NULL,
    [quarter_num]  SMALLINT     NOT NULL,
    [week_of_year] SMALLINT     NOT NULL,
    [is_weekend]   BIT          NOT NULL
);


GO

ALTER TABLE [gold].[DimDate]
    ADD CONSTRAINT [PK_DimDate] PRIMARY KEY NONCLUSTERED ([date_key] ASC) NOT ENFORCED;


GO