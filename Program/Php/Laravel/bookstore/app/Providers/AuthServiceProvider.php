<?php
// File: app/Providers/AuthServiceProvider.php
namespace App\Providers;

use Illuminate\Foundation\Support\Providers\AuthServiceProvider as ServiceProvider;
use Illuminate\Support\Facades\Gate;
use App\Models\Book;
use App\Models\User;

class AuthServiceProvider extends ServiceProvider
{
    protected $policies = [];

    public function boot()
    {
        $this->registerPolicies();

        // Gate for updating a book
        Gate::define('update-book', function (User $user, Book $book) {
            return $user->id === $book->user_id || $user->role === 'admin';
        });

        // Gate for deleting a book
        Gate::define('delete-book', function (User $user) {
            return $user->role === 'admin';
        });
    }
}