CREATE   PROC [gold].[usp_load_DimFx]
AS
BEGIN
    BEGIN TRY
        BEGIN TRANSACTION;
            TRUNCATE TABLE [gold].[DimFx];
            INSERT INTO [gold].[DimFx] (date_key, quote_currency, base_currency, rate_currency)
            SELECT date_key, currency, currency_denom, currency_rate
            FROM S_Lakehouse.ECB.ecb_daily_fx_clean;
        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@Trancount > 0
            ROLLBACK TRANSACTION;
        THROW;
    END CATCH
END

GO