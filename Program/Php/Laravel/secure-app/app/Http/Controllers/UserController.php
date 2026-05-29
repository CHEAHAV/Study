<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\Rule;

class UserController extends Controller
{
    public function showProfile()
    {
        return view('profile.show', ['user' => Auth::user()]);
    }

    public function updateProfile(Request $request)
    {
        $user = Auth::user();

        // 1. Input Validation for profile update
        $validated = $request->validate([
            'name' => ['required', 'string', 'max:255'],
            'email' => [
                'required',
                'string',
                'email',
                'max:255',
                Rule::unique('users')->ignore($user->id), // Ignore current user's email for unique check
            ],
            'current_password' => ['nullable', 'required_with:new_password', function ($attribute, $value, $fail) use ($user) {
                if (! Hash::check($value, $user->password)) {
                    $fail('The '.$attribute.' is incorrect.');
                }
            }],
            'new_password' => ['nullable', 'min:8', 'confirmed'],
        ]);

        // 2. Mass Assignment Protection (handled by fill method and specific updates)
        $user->name = $validated['name'];
        $user->email = $validated['email'];

        // Update password if new password is provided and current password is correct
        if (isset($validated['new_password'])) {
            $user->password = Hash::make($validated['new_password']); // Securely hash new password
        }

        $user->save();

        return redirect()->route('profile.show')->with('success', 'Profile updated successfully!');
    }
}
