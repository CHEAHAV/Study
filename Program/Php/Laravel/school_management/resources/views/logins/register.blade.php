@extends('master')
@section('content')
    <div class="container">
        <div>
            <h1>Register</h1>
        </div>
        <form action="{{route('register_submit')}}" method="POST">
            @csrf

            <div class="form-group mb-3">
                <input type="text" name="name" class="form-control" placeholder="Name" value="{{ old('name')}}">
                @error('name')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group mb-3">
                <input type="text" name="email" class="form-control" placeholder="Email" value="{{ old('email')}}">
                @error('email')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group mb-3">
                <input type="password" name="password" class="form-control" placeholder="Password"
                    value="{{ old('password')}}">
                @error('password')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group mb-3">
                <input type="password" name="comfirm_password" class="form-control" placeholder="Comfirm Password"
                    value="{{ old('comfirm_password')}}">
                @error('comfirm_password')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group btn-primary">
                <button type="submit" class="btn btn-primary">Register</button>
            </div>
        </form>
    </div>

@endsection