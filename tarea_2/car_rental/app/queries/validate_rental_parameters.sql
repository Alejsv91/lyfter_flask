--user_id, car_id, rental_status_id

SET search_path TO lyfter_car_rental;

SELECT 
    EXISTS (SELECT 1 FROM users WHERE id = %s) AS user_exists,
    EXISTS (SELECT 1 FROM cars WHERE id = %s) AS car_exists,
    EXISTS (SELECT 1 FROM rental_statuses WHERE id = %s) AS rental_status_id_exists;