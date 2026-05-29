@extends('layouts.app')

@section('content')
    <h1>{{ $product->name }}</h1>
    <p><strong>Description:</strong> {{ $product->description ?? 'N/A' }}</p>
    <p><strong>Quantity:</strong> {{ $product->qty }}</p>
    <p><strong>Price:</strong> ${{ number_format($product->price, 2) }}</p>
    <p><strong>Total:</strong> ${{ number_format($product->total, 2) }}</p>
    <p><strong>Total Price:</strong> ${{ number_format($product->total_price, 2) }}</p>
    <a href="{{ route('products.index') }}" class="btn btn-secondary">Back</a>
@endsection