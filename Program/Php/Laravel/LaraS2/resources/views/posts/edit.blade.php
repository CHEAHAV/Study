@extends('layouts.app')
@section('title', 'Edit post')
@section('content')
    <h1>Edit Post</h1>
    <form method="POST" action="{{route('posts.update', $post)}}" class="w-70 mx-auto"></form>
    @csrf @method('PUT')
    <div>
        <label for="title" class="form-label">Title</label>
        <input type="text" id="title" name="title" class="form-control" placeholder="Title" value="{{old('title', $post->title)}}">
        @error('title')
        <p>{{$message}}</p>
        @enderror
        <div class="mb-3">
            <label for="body" class="form-label">Content</label>
            <textarea name="body" id="body" class="form-control">{{old('$post->body')}}</textarea>
            @error('body')
            <p>{{$message}}</p>
            @enderror
        </div>
        <button type="submit" class="btn btn-primary w-100">Update</button>
    </div>
@endsection