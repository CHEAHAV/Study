<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\User;
use Illuminate\Support\Facades\Auth;
use App\Models\School;

class AuthController extends Controller
{
    public function register()
    {
        return view('logins.register');
    }

    public function register_submit(Request $request)
    {

        $request->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|email|unique:users',
            'password' => 'required|min:6|max:32',
            'comfirm_password' => 'required|same:password',

        ]);

        $user = new User();
        $user->name = $request->name;
        $user->email = $request->email;
        $user->password = bcrypt($request->password);
        $user->status = 1;

        // dd($user->toArray());
        $user->save();

        return redirect()->route('logins.login');
    }

    public function login()
    {
        return view('logins.login');
    }

    public function login_submit(Request $request)
    {

        $request->validate([
            'email' => 'required|email',
            'password' => 'required|min:6|max:32',
        ]);

        if (Auth::guard('web')->attempt(['email' => $request->email, 'password' => $request->password])) {
            return redirect()->route('schools.show');
        } else {
            return redirect()->back()->withErrors(['email' => 'Invalid credentials']);
        }
    }

    public function logout()
    {
        Auth::logout();
        return redirect()->route('logins.login');
    }

}
