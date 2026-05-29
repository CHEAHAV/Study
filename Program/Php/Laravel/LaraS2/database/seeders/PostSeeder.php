<?php

namespace Database\Seeders;

use Illuminate\Database\Console\Seeds\WithoutModelEvents;
use Illuminate\Database\Seeder;
use App\Models\Post;

class PostSeeder extends Seeder
{
    /**
     * Run the database seeds.
     */
    public function run(): void
    {
        Post::create(
            [
                'title' => 'First Blog Post',
                'body' => 'This is the body of the first blog post.'
            ]
        );

        Post::created(
            [
                'title' => 'Second Blog Post',
                'body' => 'This is the body of the second blog post.'
            ]
        );
    }
}
