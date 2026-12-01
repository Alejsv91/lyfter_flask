SET search_path TO lyfter_car_rental;

SELECT
    -- Check the USER is registered in the database
    EXISTS (SELECT 1 FROM users WHERE id = %s) AS user_exists,--1

    -- Check the CAR is registered in the database
    EXISTS (SELECT 1 FROM cars WHERE id = %s) AS car_exists,--2

    -- Validate the car don't have an active rental
    EXISTS (   
        SELECT *
        FROM rentals
        WHERE car_id = %s --3
        AND rental_status_id = %s --4
    ) AS car_has_active_rental
