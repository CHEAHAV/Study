@extends('layouts.app')

@section('content')
    <h1 class="mb-4">Create Todo</h1>
    <a href="{{ route('todos.index') }}" class="btn btn-secondary mb-3">Back to List</a>

    <form action="{{ route('todos.store') }}" method="POST">
        @csrf
        <div class="mb-3">
            <label for="title" class="form-label">Todo Title</label>
            <input type="text" name="title" id="title" class="form-control" value="{{ old('title') }}" required>
            @error('title')
                <div class="text-danger">{{ $message }}</div>
            @enderror
        </div>
        <button type="submit" class="btn btn-primary">Add Todo</button>
    </form>
@endsection