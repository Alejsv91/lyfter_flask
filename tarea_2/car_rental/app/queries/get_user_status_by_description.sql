SELECT id
FROM lyfter_car_rental.user_statuses
WHERE LOWER(TRIM(description)) = LOWER(TRIM(%s));
