SELECT
    -- Get the 'active' status id for the rental status
    (
        SELECT id
        FROM lyfter_car_rental.car_statuses
        WHERE TRIM(LOWER(description)) = TRIM(LOWER(%s)) --1
        LIMIT 1
    ) AS car_active_status_id,
    
    -- Get the 'active' status id for the car status
    (
        SELECT id
        FROM lyfter_car_rental.rental_statuses
        WHERE TRIM(LOWER(description)) = TRIM(LOWER(%s)) --2
        LIMIT 1
    ) AS rental_active_status_id,

    -- Get 'enabled' status id 
    (
        SELECT id
        FROM lyfter_car_rental.car_statuses
        WHERE TRIM(LOWER(description)) = TRIM(LOWER(%s)) --2
        LIMIT 1
    ) AS car_enable_status_id;
