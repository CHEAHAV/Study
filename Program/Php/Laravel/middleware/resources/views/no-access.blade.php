<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Access Denied</title>
    @vite('resources/css/app.css')
</head>
<body class="bg-gray-100">
    <div class="container mx-auto p-4">
        <h1 class="text-2xl font-bold text-red-600">Access Denied</h1>
        <p>{{ session('error') }}</p>
        <a href="{{ route('dashboard') }}" class="text-blue-500">Back to Dashboard</a>
    </div>
</body>
</html>