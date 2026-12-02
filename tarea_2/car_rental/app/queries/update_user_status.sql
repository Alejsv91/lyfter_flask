UPDATE lyfter_car_rental.users
SET active_account = %s,
    user_status_id = %s
WHERE id = %s
RETURNING id;
