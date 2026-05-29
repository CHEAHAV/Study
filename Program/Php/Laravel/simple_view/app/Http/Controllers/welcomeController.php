<?php
namespace App\Http\Controllers;
use Illuminate\Http\Request;
Class WelcomeController extends Controller
{
    public function show()
    {
        return view('sample');
    }
}