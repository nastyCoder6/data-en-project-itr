CREATE   PROC gold.usp_load_DimGDP
AS
BEGIN
    BEGIN TRY
        BEGIN TRANSACTION;
            TRUNCATE TABLE gold.DimGDP;
            INSERT INTO gold.DimGDP (date_year, country_code, gdp_usd)
            SELECT date_year, country_code, gdp_usd
            FROM S_Lakehouse.WB.wb_clean;
        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;
        THROW;
    END CATCH
END

GO