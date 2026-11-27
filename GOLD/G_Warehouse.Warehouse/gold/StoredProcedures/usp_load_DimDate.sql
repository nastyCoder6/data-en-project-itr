CREATE   PROC gold.usp_load_DimDate
(
    @startDate DATE = '1976-01-01',
    @endDate DATE = NULL
)

AS
BEGIN
    SET @endDate = SYSDATETIME();
    BEGIN TRY
        BEGIN TRANSACTION
            TRUNCATE TABLE gold.DimDate;
            INSERT INTO gold.DimDate 
            (
                date_key,
                full_date,
                year_num,
                month_num,
                month_day,
                month_name,
                day_name,
                day_of_week,
                quarter_num,
                week_of_year,
                is_weekend
            )
            SELECT
                cast (format (full_date, 'yyyyMMdd') AS INT) AS date_key,
                full_date,
                year (full_date) AS year_num,
                month (full_date) AS month_num,
                day (full_date) AS month_day,
                DATENAME(month, full_date) as month_name,
                DATENAME(weekday, full_date) as day_name,
                DATEPART(weekday, full_date) as day_of_week,
                DATEPART(quarter, full_date) as quarter_num,
                DATEPART(iso_week, full_date) as week_of_year,
                CASE
                    WHEN DATENAME(WEEKDAY, full_date) IN ('Saturday', 'Sunday')
                        THEN CAST(1 AS BIT)
                    ELSE CAST(0 AS BIT)
                END
            FROM 
            (
                SELECT DATEADD (DAY, value, @startDate) AS full_date
                FROM GENERATE_SERIES (0, DATEDIFF (DAY, @startDate, @endDate), 1)
            ) AS dates;
        COMMIT TRANSACTION
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK;
        THROW;
    END CATCH
END

GO