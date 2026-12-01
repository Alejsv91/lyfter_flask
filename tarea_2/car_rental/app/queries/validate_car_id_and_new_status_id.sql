SELECT 
    EXISTS (SELECT 1 FROM lyfter_car_rental.cars WHERE id = %s) AS car_exists,
    EXISTS (SELECT 1 FROM lyfter_car_rental.car_statuses WHERE id = %s) AS status_exists_by_id;
