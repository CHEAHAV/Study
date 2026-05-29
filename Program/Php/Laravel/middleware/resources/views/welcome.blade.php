<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Welcome</title>
    @vite('resources/css/app.css')
</head>
<body class="bg-gray-100">
    <div class="container mx-auto p-4">
        <h1 class="text-2xl font-bold">Welcome to the App</h1>
        @if (Auth::check())
            <p>Hello, {{ Auth::user()->name }}!</p>
            <a href="{{ route('dashboard') }}" class="text-blue-500">Go to Dashboard</a>
            <form action="{{ route('logout') }}" method="POST" class="inline">
                @csrf
                <button type="submit" class="text-red-500">Logout</button>
            </form>
        @else
            <p>Please <a href="{{ route('login') }}" class="text-blue-500">login</a> or <a href="{{ route('register') }}" class="text-blue-500">register</a>.</p>
        @endif
    </div>
</body>
</html>