@extends('master')
@section('content')

<div class="container my-5">
    <div class="card shadow-lg border-0 rounded-4">
        <div class="card-header bg-gradient-primary text-white text-center py-4 rounded-top-4">
            <h1 class="mb-0 fw-bold">Edit Student</h1>
        </div>
        <div class="card-body p-4 p-md-5">
            <form action="{{ route('schools.update_submit', $stu->id) }}" method="POST" enctype="multipart/form-data" novalidate>
                @csrf
                <div class="row g-4">
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="text" class="form-control @error('code') is-invalid @enderror" name="code" id="code" placeholder="Student Code" value="{{ old('code', $stu->code) }}" maxlength="100" required>
                            <label for="code" class="form-label"><i class="bi bi-hash me-2"></i>Student Code</label>
                            @error('code')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="text" class="form-control @error('name') is-invalid @enderror" name="name" id="name" placeholder="Full Name" value="{{ old('name', $stu->name) }}" maxlength="100" required>
                            <label for="name" class="form-label"><i class="bi bi-person me-2"></i>Full Name</label>
                            @error('name')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <select class="form-select @error('gender') is-invalid @enderror" name="gender" id="gender" required>
                                <option value="" disabled>Select Gender</option>
                                <option value="Male" {{ old('gender', $stu->gender) == 'Male' ? 'selected' : '' }}>Male</option>
                                <option value="Female" {{ old('gender', $stu->gender) == 'Female' ? 'selected' : '' }}>Female</option>
                                <option value="Other" {{ old('gender', $stu->gender) == 'Other' ? 'selected' : '' }}>Other</option>
                            </select>
                            <label for="gender" class="form-label"><i class="bi bi-gender-ambiguous me-2"></i>Gender</label>
                            @error('gender')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="text" class="form-control @error('address') is-invalid @enderror" name="address" id="address" placeholder="Address" value="{{ old('address', $stu->address) }}" maxlength="100">
                            <label for="address" class="form-label"><i class="bi bi-geo-alt me-2"></i>Address</label>
                            @error('address')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="text" class="form-control @error('course') is-invalid @enderror" name="course" id="course" placeholder="Course Name" value="{{ old('course', $stu->course) }}" maxlength="50" required>
                            <label for="course" class="form-label"><i class="bi bi-book me-2"></i>Course</label>
                            @error('course')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="row g-2">
                            <div class="col-6">
                                <div class="form-floating mb-3">
                                    <input type="time" class="form-control @error('start_time') is-invalid @enderror" name="start_time" id="start_time" value="{{ old('start_time', $stu->start_time) }}" required>
                                    <label for="start_time" class="form-label"><i class="bi bi-clock me-2"></i>Class Start Time</label>
                                    @error('start_time')
                                        <div class="invalid-feedback">{{ $message }}</div>
                                    @enderror
                                </div>
                            </div>
                            <div class="col-6">
                                <div class="form-floating mb-3">
                                    <input type="time" class="form-control @error('end_time') is-invalid @enderror" name="end_time" id="end_time" value="{{ old('end_time', $stu->end_time) }}" required>
                                    <label for="end_time" class="form-label"><i class="bi bi-clock-fill me-2"></i>Class End Time</label>
                                    @error('end_time')
                                        <div class="invalid-feedback">{{ $message }}</div>
                                    @enderror
                                </div>
                            </div>
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="number" step="0.01" class="form-control @error('price') is-invalid @enderror" name="price" id="price" placeholder="Course Price" value="{{ old('price', $stu->price) }}" required>
                            <label for="price" class="form-label"><i class="bi bi-currency-dollar me-2"></i>Course Price</label>
                            @error('price')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="text" class="form-control @error('day') is-invalid @enderror" name="day" id="day" placeholder="e.g., Monday, Wednesday" value="{{ old('day', $stu->day) }}" maxlength="100" required>
                            <label for="day" class="form-label"><i class="bi bi-calendar-week me-2"></i>Day to Learn</label>
                            @error('day')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="tel" class="form-control @error('phone') is-invalid @enderror" name="phone" id="phone" placeholder="Phone Number" value="{{ old('phone', $stu->phone) }}" maxlength="50" required>
                            <label for="phone" class="form-label"><i class="bi bi-telephone me-2"></i>Phone Number</label>
                            @error('phone')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="mb-3">
                            <label for="photo" class="form-label"><i class="bi bi-image me-2"></i>Upload Photo (Optional)</label>
                            <input type="file" class="form-control @error('photo') is-invalid @enderror" name="photo" id="photo" accept="image/*">
                            @if ($stu->photo)
                                <div class="mt-2">
                                    <img src="{{ asset('uploads/' . $stu->photo) }}" width="100" class="rounded" alt="Current Photo">
                                    <small class="text-muted">Current photo</small>
                                </div>
                            @endif
                            @error('photo')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="datetime-local" class="form-control @error('start_course') is-invalid @enderror" name="start_course" id="start_course" value="{{ old('start_course', \Carbon\Carbon::parse($stu->start_course)->format('Y-m-d\TH:i')) }}" required>
                            <label for="start_course" class="form-label"><i class="bi bi-calendar-event me-2"></i>Start Date</label>
                            @error('start_course')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="datetime-local" class="form-control @error('end_course') is-invalid @enderror" name="end_course" id="end_course" value="{{ old('end_course', \Carbon\Carbon::parse($stu->end_course)->format('Y-m-d\TH:i')) }}" required>
                            <label for="end_course" class="form-label"><i class="bi bi-calendar-check me-2"></i>End Date</label>
                            @error('end_course')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                    <div class="col-md-6">
                        <div class="form-floating mb-3">
                            <input type="text" class="form-control @error('place') is-invalid @enderror" name="place" id="place" placeholder="Place" value="{{ old('place', $stu->place) }}" maxlength="100" required>
                            <label for="place" class="form-label"><i class="bi bi-geo me-2"></i>Place</label>
                            @error('place')
                                <div class="invalid-feedback">{{ $message }}</div>
                            @enderror
                        </div>
                    </div>
                </div>
                <div class="text-end mt-4">
                    <button type="submit" class="btn btn-primary btn-lg px-5">
                        <i class="bi bi-check-circle me-2"></i>Update Student
                    </button>
                </div>
            </form>
        </div>
    </div>
</div>

@endsection