<?php

namespace App\Http\Controllers\Auth;

use App\Http\Controllers\Controller;
use App\Models\User;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\Rules\Password; // For strong password rules

class RegisterController extends Controller
{
    public function showRegistrationForm()
    {
        return view('auth.register');
    }

    public function register(Request $request)
    {
        // 1. Input Validation
        $validated = $request->validate([
            'name' => ['required', 'string', 'max:255'],
            'email' => ['required', 'string', 'email', 'max:255', 'unique:users'],
            'password' => ['required', 'confirmed', Password::min(8) // Minimum 8 characters
                                    ->letters() // At least one letter
                                    ->mixedCase() // At least one uppercase and one lowercase letter
                                    ->numbers() // At least one number
                                    ->symbols() // At least one symbol
                                ],
        ]);

        // 2. Password Hashing & Mass Assignment Protection
        $user = User::create([
            'name' => $validated['name'],
            'email' => $validated['email'],
            'password' => Hash::make($validated['password']), // Secure password hashing
        ]);

        auth()->login($user); // Log the user in after registration

        session()->regenerate(); // Regenerate session ID after login for security

        return redirect('/dashboard')->with('success', 'Registration successful!');
    }
}