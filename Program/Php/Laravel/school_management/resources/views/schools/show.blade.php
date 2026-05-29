@extends('master')
@section('content')

<div class="container my-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
        <h1 class="fw-bold">Student List</h1>
        <a href="{{ route('schools.create') }}" class="btn btn-primary">
            <i class="bi bi-plus-circle me-2"></i>Add Student
        </a>
    </div>
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-body p-0">
            <div class="table-responsive">
                <table class="table table-striped table-hover mb-0">
                    <thead class="bg-gradient-primary text-white">
                        <tr>
                            <th>Code</th>
                            <th>Name</th>
                            <th>Gender</th>
                            <th>Address</th>
                            <th>Course</th>
                            <th>Start Time</th>
                            <th>End Time</th>
                            <th>Price</th>
                            <th>Day</th>
                            <th>Phone</th>
                            <th>Photo</th>
                            <th>Start Course</th>
                            <th>End Course</th>
                            <th>Place</th>
                            <th>Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        @foreach ($students as $item)
                            <tr>
                                <td>{{ $item->code }}</td>
                                <td>{{ $item->name }}</td>
                                <td>{{ $item->gender }}</td>
                                <td>{{ $item->address ?? 'N/A' }}</td>
                                <td>{{ $item->course }}</td>
                                <td>{{ $item->start_time }}</td>
                                <td>{{ $item->end_time }}</td>
                                <td>{{ number_format($item->price, 2) }}</td>
                                <td>{{ $item->day }}</td>
                                <td>{{ $item->phone }}</td>
                                <td>
                                    <img src="{{ asset('uploads/' . $item->photo) }}" width="100" class="rounded" alt="Student Photo">
                                </td>
                                <td>{{ \Carbon\Carbon::parse($item->start_course)->format('Y-m-d H:i') }}</td>
                                <td>{{ \Carbon\Carbon::parse($item->end_course)->format('Y-m-d H:i') }}</td>
                                <td>{{ $item->place }}</td>
                                <td>
                                    <a href="{{ route('schools.update', $item->id) }}" class="btn btn-primary btn-sm">
                                        <i class="bi bi-pencil me-1"></i>Edit
                                    </a>
                                    <a href="{{ route('schools.delete', $item->id) }}" class="btn btn-danger btn-sm" onclick="return confirm('Are you sure you want to delete this student?')">
                                        <i class="bi bi-trash me-1"></i>Delete
                                    </a>
                                </td>
                            </tr>
                        @endforeach
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</div>

@endsection