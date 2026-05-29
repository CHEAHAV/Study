@extends('layouts.app')

@section('title', 'Homepage')

@section('content')
    <div>
        <h2 style="color: red">Welcome to the Project!</h2>
        <p>This is a basic demonstration of using Blade layouts in Laravel 12.</p>
        <p>Blade is the simple, yet powerful templating engine that is included with Laravel. Unlike some PHP templating engines, Blade does not restrict you from using plain PHP code in your templates. In fact, all Blade templates are compiled into plain PHP code and cached until they are modified, meaning Blade adds essentially zero overhead to your application. </p>
    </div>
@endsection