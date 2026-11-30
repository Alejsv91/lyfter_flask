SET search_path TO lyfter_car_rental;

SELECT 
    EXISTS (SELECT 1 FROM users WHERE username = %s) AS username_exists,
    EXISTS (SELECT 1 FROM users WHERE email = %s) AS email_exists;
