@extends('layouts.app')
@section('title', 'Show Post')
@section('content')
    <h1>{{$post->title}}</h1>
    <p>{{$post->body}}</p>
    <a href="{{route('posts.index')}}" class="btn btn-primary w-100">Back</a>
@endsection