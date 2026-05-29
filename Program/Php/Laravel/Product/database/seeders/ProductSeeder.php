<?php
namespace Database\Seeders;

use App\Models\Product;
use Illuminate\Database\Seeder;

class ProductSeeder extends Seeder
{
    public function run()
    {
        $products = [
            [
                'name' => 'Angkor Beer',
                'description' => 'Popular Cambodian beer',
                'qty' => 50,
                'price' => 1.50,
                'total' => 75.00,
                'total_price' => 75.00,
            ],
            [
                'name' => 'Fish Amok',
                'description' => 'Traditional Cambodian curry dish',
                'qty' => 20,
                'price' => 5.00,
                'total' => 100.00,
                'total_price' => 100.00,
            ],
            [
                'name' => 'Silk Scarf',
                'description' => 'Handwoven Cambodian silk scarf',
                'qty' => 30,
                'price' => 10.00,
                'total' => 300.00,
                'total_price' => 300.00,
            ],
            [
                'name' => 'Kampot Pepper',
                'description' => 'World-famous Cambodian pepper',
                'qty' => 100,
                'price' => 2.00,
                'total' => 200.00,
                'total_price' => 200.00,
            ],
            [
                'name' => 'Sticky Rice',
                'description' => 'Cambodian glutinous rice',
                'qty' => 60,
                'price' => 1.20,
                'total' => 72.00,
                'total_price' => 72.00,
            ],
            [
                'name' => 'Palm Sugar',
                'description' => 'Traditional Cambodian sweetener',
                'qty' => 40,
                'price' => 3.00,
                'total' => 120.00,
                'total_price' => 120.00,
            ],
            [
                'name' => 'Bamboo Basket',
                'description' => 'Handcrafted Cambodian basket',
                'qty' => 25,
                'price' => 8.00,
                'total' => 200.00,
                'total_price' => 200.00,
            ],
            [
                'name' => 'Prahok',
                'description' => 'Fermented fish paste',
                'qty' => 15,
                'price' => 4.00,
                'total' => 60.00,
                'total_price' => 60.00,
            ],
            [
                'name' => 'Krama Scarf',
                'description' => 'Traditional Cambodian checkered scarf',
                'qty' => 35,
                'price' => 6.00,
                'total' => 210.00,
                'total_price' => 210.00,
            ],
            [
                'name' => 'Coconut Water',
                'description' => 'Fresh Cambodian coconut water',
                'qty' => 80,
                'price' => 0.50,
                'total' => 40.00,
                'total_price' => 40.00,
            ],
        ];

        foreach ($products as $product) {
            Product::create($product);
        }
    }
}