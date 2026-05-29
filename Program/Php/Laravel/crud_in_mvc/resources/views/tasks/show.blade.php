@extends('layouts.app')

@section('content')
    <h1>{{ $task->title }}</h1>
    <p><strong>Description:</strong> {{ $task->description ?? 'None' }}</p>
    <p><strong>Status:</strong> {{ $task->completed ? 'Completed' : 'Pending' }}</p>
    <a href="{{ route('tasks.index') }}" class="btn btn-secondary">Back</a>
    <a href="{{ route('tasks.edit', $task) }}" class="btn btn-warning">Edit</a>
@endsection