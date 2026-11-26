CREATE   PROC [gold].[usp_load_DimZone]
AS
BEGIN
    BEGIN TRY
        BEGIN TRANSACTION;
            TRUNCATE TABLE [gold].[DimZone];
            INSERT INTO [gold].[DimZone] (location_id, borough, zone, zone_group)
            SELECT LocationID, Borough, Zone, service_zone
            FROM S_Lakehouse.NYC_TLC.taxi_zone_lookup;
        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        IF @@Trancount > 0
            ROLLBACK TRANSACTION;
        THROW;
    END CATCH
END

GO