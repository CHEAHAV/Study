<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.6/dist/css/bootstrap.min.css" rel="stylesheet"
        integrity="sha384-4Q6Gf2aSP4eDXB8Miphtr37CMZZQ5oXLH2yaXMJ2w8e2ZtHTl7GptT4jmndRuHDT" crossorigin="anonymous">
    <title>Master</title>
    <style>
        .navbar-title {
            margin: 0 auto;
            font-weight: bold;
            color:red;
            text-transform: uppercase;
        }
         .bg-gradient-primary {
            background: linear-gradient(90deg, #007bff, #00b7eb);
        }
        .card {
            border-radius: 1rem;
        }
        .form-control, .form-select {
            border-radius: 0.5rem;
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
        }
        .form-control:focus, .form-select:focus {
            border-color: #007bff;
            box-shadow: 0 0 0 0.25rem rgba(0, 123, 255, 0.25);
        }
        .btn-primary {
            border-radius: 0.5rem;
            transition: transform 0.2s ease;
        }
        .btn-primary:hover {
            transform: translateY(-2px);
        }
        .form-floating > label {
            color: #495057;
        }
        
        .bg-gradient-primary {
            background: linear-gradient(90deg, #007bff, #00b7eb);
        }
        .card {
            border-radius: 1rem;
        }
        .table th {
            font-weight: 600;
        }
        .table-hover tbody tr:hover {
            background-color: #f8f9fa;
        }
        .btn-sm {
            border-radius: 0.3rem;
        }
        
        .bg-gradient-primary {
            background: linear-gradient(90deg, #007bff, #00b7eb);
        }
        .card {
            border-radius: 1rem;
        }
        .form-control, .form-select {
            border-radius: 0.5rem;
            transition: border-color 0.3s ease, box-shadow 0.3s ease;
        }
        .form-control:focus, .form-select:focus {
            border-color: #007bff;
            box-shadow: 0 0 0 0.25rem rgba(0, 123, 255, 0.25);
        }
        .btn-primary {
            border-radius: 0.5rem;
            transition: transform 0.2s ease;
        }
        .btn-primary:hover {
            transform: translateY(-2px);
        }
        .form-floating > label {
            color: #495057;
        }
    </style>
</head>

<body>

    <nav class="navbar navbar-expand-lg bg-body-tertiary">
        <div class="container-fluid">
            <button class="navbar-toggler" type="button" data-bs-toggle="collapse"
                data-bs-target="#navbarSupportedContent" aria-controls="navbarSupportedContent" aria-expanded="false"
                aria-label="Toggle navigation">
                <span class="navbar-toggler-icon"></span>
            </button>
            <div class="collapse navbar-collapse justify-content-center" id="navbarSupportedContent">
                <ul class="navbar-nav">
                    <li class="nav-item">
                        <h3 class="navbar-title">School Management</h3>
                    </li>
                </ul>
            </div>
            <div class="d-flex">
                @guest
                    <a href="{{route('logins.register')}}" class="btn btn-primary me-2">Register</a>
                    <a href="{{route('logins.login')}}" class="btn btn-secondary me-2">Login</a>
                @endguest
                @auth
                    <a href="{{route('logins.logout')}}" class="btn btn-danger">Logout</a>
                @endauth
            </div>
        </div>
    </nav>

    @yield('content')
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.6/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-j1CDi7MgGQ12Z7Qab0qlWQ/Qqz24Gc6BM0thvEMVjHnfYGF0rmFCozFSxQBxwHKO"
        crossorigin="anonymous"></script>
</body>

</html>