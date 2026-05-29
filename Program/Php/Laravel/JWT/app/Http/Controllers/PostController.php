<?php
namespace App\Http\Controllers;
use Illuminate\Http\Request;

class PostController extends Controller
{
    public function index()
    {
        return response()->json(['message' => 'List of posts', 'data' => []]);
    }

    public function store(Request $request)
    {
        return response()->json(['message' => 'Post created successfully'], 201);
    }

    public function destroy($id)
    {
        return response()->json(['message' => 'Post deleted successfully']);
    }
}