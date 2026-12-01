SET search_path TO lyfter_car_rental;


SELECT *
FROM rental_statuses
WEHRE LOWER(description) = TRIM(LOWER(%s))
RETURNING id;