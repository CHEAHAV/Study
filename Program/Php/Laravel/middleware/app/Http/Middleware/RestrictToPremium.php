<?php

namespace App\Http\Middleware;

use Closure;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;

class RestrictToPremium
{
    public function handle(Request $request, Closure $next)
    {
        if (Auth::check() && Auth::user()->subscription_status === 'premium') {
            return $next($request); // Allow access for premium users
        }

        return redirect('/no-access')->with('error', 'You need a premium subscription to access this content.');
    }
}