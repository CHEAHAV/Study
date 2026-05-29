<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Premium Content</title>
    @vite('resources/css/app.css')
</head>
<body class="bg-gray-100">
    <div class="container mx-auto p-4">
        <h1 class="text-2xl font-bold">Premium Content</h1>
        <p>This is exclusive content for premium users only!</p>
        <a href="{{ route('dashboard') }}" class="text-blue-500">Back to Dashboard</a>
    </div>
</body>
</html>