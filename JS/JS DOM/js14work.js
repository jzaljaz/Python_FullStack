foods=[
  {
    "id": 51,
    "food_name": "Chicken Tikka",
    "meal_type": "Dinner",
    "quantity": "6 Pieces",
    "calories": 360,
    "date": "2026-09-26",
    "food_type": "Non-Vegetarian",
    "rating": 4.5
  },
  {
    "id": 52,
    "food_name": "Vegetable Noodles",
    "meal_type": "Lunch",
    "quantity": "1 Plate",
    "calories": 390,
    "date": "2026-09-26",
    "food_type": "Vegetarian",
    "rating": 4.2
  },
  {
    "id": 53,
    "food_name": "Masala Dosa",
    "meal_type": "Breakfast",
    "quantity": "2 Pieces",
    "calories": 320,
    "date": "2026-09-27",
    "food_type": "Vegetarian",
    "rating": 4.6
  },
  {
    "id": 54,
    "food_name": "Chicken Biryani",
    "meal_type": "Lunch",
    "quantity": "1 Plate",
    "calories": 450,
    "date": "2026-09-27",
    "food_type": "Non-Vegetarian",
    "rating": 4.8
  },
  {
    "id": 55,
    "food_name": "Fruit Salad",
    "meal_type": "Snack",
    "quantity": "1 Bowl",
    "calories": 150,
    "date": "2026-09-28",
    "food_type": "Vegetarian",
    "rating": 4.3
  },
  {
    "id": 56,
    "food_name": "Fish Curry",
    "meal_type": "Dinner",
    "quantity": "1 Bowl",
    "calories": 280,
    "date": "2026-09-28",
    "food_type": "Non-Vegetarian",
    "rating": 4.5
  },
  {
    "id": 57,
    "food_name": "Idli",
    "meal_type": "Breakfast",
    "quantity": "3 Pieces",
    "calories": 180,
    "date": "2026-09-29",
    "food_type": "Vegetarian",
    "rating": 4.4
  },
  {
    "id": 58,
    "food_name": "Paneer Butter Masala",
    "meal_type": "Dinner",
    "quantity": "1 Bowl",
    "calories": 320,
    "date": "2026-09-29",
    "food_type": "Vegetarian",
    "rating": 4.7
  },
  {
    "id": 59,
    "food_name": "Mutton Biryani",
    "meal_type": "Lunch",
    "quantity": "1 Plate",
    "calories": 550,
    "date": "2026-09-30",
    "food_type": "Non-Vegetarian",
    "rating": 4.9
  },
  {
    "id": 60,
    "food_name": "Vegetable Soup",
    "meal_type": "Dinner",
    "quantity": "1 Bowl",
    "calories": 140,
    "date": "2026-09-30",
    "food_type": "Vegetarian",
    "rating": 4.1
  },
  {
    "id": 61,
    "food_name": "Omelette",
    "meal_type": "Breakfast",
    "quantity": "2 Eggs",
    "calories": 220,
    "date": "2026-10-01",
    "food_type": "Non-Vegetarian",
    "rating": 4.4
  },
  {
    "id": 62,
    "food_name": "Veg Fried Rice",
    "meal_type": "Lunch",
    "quantity": "1 Plate",
    "calories": 380,
    "date": "2026-10-01",
    "food_type": "Vegetarian",
    "rating": 4.2
  },
  {
    "id": 63,
    "food_name": "Chicken Shawarma",
    "meal_type": "Snack",
    "quantity": "1 Roll",
    "calories": 420,
    "date": "2026-10-02",
    "food_type": "Non-Vegetarian",
    "rating": 4.6
  },
  {
    "id": 64,
    "food_name": "Chapati",
    "meal_type": "Dinner",
    "quantity": "3 Pieces",
    "calories": 240,
    "date": "2026-10-02",
    "food_type": "Vegetarian",
    "rating": 4.0
  },
  {
    "id": 65,
    "food_name": "Puttu and Kadala Curry",
    "meal_type": "Breakfast",
    "quantity": "1 Serving",
    "calories": 350,
    "date": "2026-10-03",
    "food_type": "Vegetarian",
    "rating": 4.7
  }
]

function populatedata(foods) {
    let htmldata = "";

    for (let i of foods) {

        htmldata += `
            <div class="col-md-4 mb-4">
                <div class="card shadow">
                    <div class="card-body">
                        <h5 class="card-title">${i.food_name}</h5>

                        <p>Meal Type: ${i.meal_type}</p>
                        <p>Quantity: ${i.quantity}</p>
                        <p>Calories: ${i.calories} kcal</p>
                        <p>Date: ${i.date}</p>
                        <p>Food Type: ${i.food_type}</p>
                        <p>Rating: ${i.rating}</p>
                    </div>
                </div>
            </div>
        `;
    }

    document.getElementById('fooddata').innerHTML = htmldata;
}

populatedata(foods);


