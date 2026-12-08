SET search_path TO lyfter_car_rental;

SELECT
    EXISTS (SELECT 1 FROM models WHERE id = %s) AS model_exists,
    EXISTS (SELECT 1 FROM car_statuses WHERE id = %s) AS car_status_exists;