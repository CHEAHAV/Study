@extends('layouts.app')

@section('content')
    <h1 class="mb-4">Todo List</h1>
    <a href="{{ route('todos.create') }}" class="btn btn-primary mb-3">Add New Todo</a>

    @if ($todos->isEmpty())
        <p>No todos yet.</p>
    @else
        <ul class="list-group">
            @foreach ($todos as $todo)
                <li class="list-group-item d-flex justify-content-between align-items-center">
                    <div>
                        <form action="{{ route('todos.update', $todo) }}" method="POST" style="display: inline;">
                            @csrf
                            @method('PUT')
                            <input type="checkbox" name="is_completed" {{ $todo->is_completed ? 'checked' : '' }} onchange="this.form.submit()">
                            <span class="{{ $todo->is_completed ? 'text-decoration-line-through' : '' }}">
                                {{ $todo->title }}
                            </span>
                        </form>
                    </div>
                    <form action="{{ route('todos.destroy', $todo) }}" method="POST">
                        @csrf
                        @method('DELETE')
                        <button type="submit" class="btn btn-danger btn-sm" onclick="return confirm('Are you sure?')">Delete</button>
                    </form>
                </li>
            @endforeach
        </ul>
    @endif
@endsection