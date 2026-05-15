-- TRUNCATE food_items RESTART IDENTITY CASCADE; -- Uncomment to clear existing items first

INSERT INTO food_items ("FoodName", "Category", "Price", "Description", "ImageName") VALUES
-- Pizzas
('Classic Margherita', 'Pizza', 299, 'Simple perfection with fresh basil, mozzarella, and tomato sauce.', 'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?auto=format&fit=crop&q=80&w=600'),
('Double Cheese Margherita', 'Pizza', 399, 'Extra loaded with mozzarella and cheddar cheese.', 'https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&q=80&w=600'),
('Pepperoni Feast', 'Pizza', 449, 'Generous servings of spicy pepperoni on a thin crust.', 'https://images.unsplash.com/photo-1628840042765-356cda07504e?auto=format&fit=crop&q=80&w=600'),
('Veggie Supreme', 'Pizza', 429, 'Loaded with olives, capsicum, onion, corn, and mushrooms.', 'https://images.unsplash.com/photo-1571407970349-bc81e7e96d47?auto=format&fit=crop&q=80&w=600'),
('BBQ Chicken Pizza', 'Pizza', 499, 'Grilled chicken chunks with smoky BBQ sauce and onions.', 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&q=80&w=600'),

-- Burgers
('Crispy Veg Burger', 'Burger', 149, 'Classic veg patty with lettuce and mayo.', 'https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&q=80&w=600'),
('Cheese Burst Burger', 'Burger', 199, 'Juicy veg patty with a melting cheese center.', 'https://images.unsplash.com/photo-1572802419224-296b0aeee0d9?auto=format&fit=crop&q=80&w=600'),
('Spicy Chicken Zinger', 'Burger', 249, 'Crunchy fried chicken fillet with spicy sauce.', 'https://images.unsplash.com/photo-1610440042657-612c34d95e9f?auto=format&fit=crop&q=80&w=600'),
('Double Patty Maharaja', 'Burger', 299, 'A giant burger with double chicken patties and egg.', 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&q=80&w=600'),
('Classic Beef Burger', 'Burger', 349, 'Premium grilled beef patty with caramelized onions.', 'https://images.unsplash.com/photo-1551782450-a2132b4ba21d?auto=format&fit=crop&q=80&w=600'),

-- Indian
('Butter Chicken', 'Indian', 389, 'Tender chicken in a creamy tomato and butter gravy.', 'https://images.unsplash.com/photo-1603894584114-60317586754a?auto=format&fit=crop&q=80&w=600'),
('Paneer Tikka Masala', 'Indian', 329, 'Grilled paneer cubes in a spiced tomato gravy.', 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?auto=format&fit=crop&q=80&w=600'),
('Hyderabadi Chicken Biryani', 'Indian', 299, 'Fragrant basmati rice cooked with spiced chicken and herbs.', 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?auto=format&fit=crop&q=80&w=600'),
('Dal Makhani', 'Indian', 249, 'Slow-cooked black lentils with cream and butter.', 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&q=80&w=600'),
('Garlic Naan (2 pcs)', 'Indian', 99, 'Soft tandoori bread with garlic and butter.', 'https://images.unsplash.com/photo-1601050690597-df056fb04791?auto=format&fit=crop&q=80&w=600'),
('Chole Bhature', 'Indian', 179, 'Spiced chickpeas served with fluffy fried bread.', 'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&q=80&w=600'),

-- Healthy & Salads
('Greek Salad', 'Healthy', 249, 'Fresh cucumbers, tomatoes, olives, and feta cheese.', 'https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?auto=format&fit=crop&q=80&w=600'),
('Quinoa Buddha Bowl', 'Healthy', 349, 'Protein-packed quinoa with roasted veggies and avocado.', 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&q=80&w=600'),
('Avocado Toast', 'Healthy', 299, 'Toasted sourdough with mashed avocado and chili flakes.', 'https://images.unsplash.com/photo-1525351484163-7529414344d8?auto=format&fit=crop&q=80&w=600'),

-- Sushi & Pan-Asian
('Salmon Nigiri', 'Sushi', 599, 'Fresh salmon slices over pressed seasoned rice.', 'https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&q=80&w=600'),
('California Roll', 'Sushi', 499, 'Crab meat, avocado, and cucumber rolled in seaweed.', 'https://images.unsplash.com/photo-1553621042-f6e147245754?auto=format&fit=crop&q=80&w=600'),
('Chicken Hakka Noodles', 'Pan-Asian', 229, 'Wok-tossed noodles with chicken and vegetables.', 'https://images.unsplash.com/photo-1585032226651-759b368d7246?auto=format&fit=crop&q=80&w=600'),
('Veg Dim Sums (6 pcs)', 'Pan-Asian', 199, 'Steamed dumplings with mixed vegetable filling.', 'https://images.unsplash.com/photo-1496116218417-1a781b1c416c?auto=format&fit=crop&q=80&w=600'),

-- Desserts
('Chocolate Lava Cake', 'Dessert', 149, 'Gooey chocolate center in a warm sponge cake.', 'https://images.unsplash.com/photo-1624353365286-3f8d62daad51?auto=format&fit=crop&q=80&w=600'),
('New York Cheesecake', 'Dessert', 299, 'Classic creamy cheesecake with a graham cracker crust.', 'https://images.unsplash.com/photo-1533134242443-d4fd215305ad?auto=format&fit=crop&q=80&w=600'),
('Tiramisu', 'Dessert', 279, 'Italian coffee-flavored dessert with mascarpone.', 'https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?auto=format&fit=crop&q=80&w=600'),
('Gulab Jamun (2 pcs)', 'Dessert', 89, 'Soft milk-based balls soaked in sugar syrup.', 'https://images.unsplash.com/photo-1593560708920-61dd98c46a4e?auto=format&fit=crop&q=80&w=600'),

-- Beverages
('Classic Cold Coffee', 'Beverages', 129, 'Rich and creamy coffee served chilled.', 'https://images.unsplash.com/photo-1517701604599-bb29b565090c?auto=format&fit=crop&q=80&w=600'),
('Fresh Lime Soda', 'Beverages', 89, 'Refreshing lemon juice with soda and mint.', 'https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?auto=format&fit=crop&q=80&w=600'),
('Mango Milkshake', 'Beverages', 159, 'Made with real Alphonso mangoes and milk.', 'https://images.unsplash.com/photo-1546173159-315724a31696?auto=format&fit=crop&q=80&w=600'),
('Hot Masala Tea', 'Beverages', 59, 'Traditional Indian tea brewed with spices.', 'https://images.unsplash.com/photo-1561336313-0bd5e0b27ec8?auto=format&fit=crop&q=80&w=600');
