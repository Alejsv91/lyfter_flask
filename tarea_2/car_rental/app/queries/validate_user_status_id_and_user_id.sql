SELECT 
    EXISTS (SELECT 1 FROM lyfter_car_rental.user_statuses WHERE id = %s) AS user_status_exists,
    EXISTS (SELECT 1 FROM lyfter_car_rental.users WHERE id = %s) AS user_exists;
