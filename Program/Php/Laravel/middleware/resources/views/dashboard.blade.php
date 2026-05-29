<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Dashboard</title>
    @vite('resources/css/app.css')
</head>
<body class="bg-gray-100">
    <div class="container mx-auto p-4">
        <h1 class="text-2xl font-bold">Dashboard</h1>
        <p>Welcome, {{ Auth::user()->name }}! Your subscription: {{ Auth::user()->subscription_status }}</p>
        <a href="{{ route('premium') }}" class="text-blue-500">View Premium Content</a>
        <form action="{{ route('logout') }}" method="POST" class="inline">
            @csrf
            <button type="submit" class="text-red-500">Logout</button>
        </form>
    </div>
</body>
</html>