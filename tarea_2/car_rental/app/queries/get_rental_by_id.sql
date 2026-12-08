SELECT user_id, car_id
        FROM lyfter_car_rental.rentals
        WHERE id = %s;