<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Book;

class BookController extends Controller
{
    public function store(Request $request)
    {

        $request->validate([
            'title' => 'required',
            'slug' => 'required',
            'description' => 'required',
            'cover' => 'required|image|mimes:jpg, jpeg, png, gif|max:2048'
        ]);

        $book = new Book();

        $book->title = $request->title;
        $book->slug = strtolower(str_replace('', '-', $request->slug));
        $book->description = $request->description;

        $extension = $request->file('cover')->extension();
        $filename = date('YmdHis') . '.' . $extension;
        $request->file('cover')->move(public_path('uploads/'), $filename);
        $book->cover = $filename;

        $book->save();

        return redirect()->route('books.show')->with('success','Book added success...!');
    }

    public function show()
    {
        $books = Book::orderBy("id", 'asc')->get();
        return view('books.show', compact('books'));
    }

    public function edit($id)
    {
        $book = Book::where('id', $id)->first();
        return view('books.edit', compact('book'));
    }

    public function update($id, Request $request)
    {
        $book = Book::where('id', $id)->first();

        $request->validate([
            'title' => 'required',
            'slug' => 'required',
            'description' => 'required',
            'cover' => 'required|image|mimes:jpg, jpeg, png, gif|max:2048'
        ]);

        if ($request->hasFile('cover')) {
            $request->validate([
                'cover' => 'required|image|mimes:jpg, jpeg, png, gif|max:2048'
            ]);
            if (file_exists(public_path('uploads/' . $book->cover)) and !empty($book->cover)) {
                unlink(public_path('uploads/' . $book->cover));
            }
            $extension = $request->file('cover')->extension();
            $filename = date('YmdHis') . '.' . $extension;
            $request->file('cover')->move(public_path('uploads/'), $filename);
        }

        $book->title = $request->title;
        $book->slug = strtolower(str_replace('', '-', $request->slug));
        $book->description = $request->description;
        $book->cover = $filename;

        $book->update();

        return redirect()->route('books.show');
    }

    public function delete($id)
    {
        $book = Book::where('id', $id)->first();

        if (file_exists(public_path('uploads/' . $book->cover)) and !empty($book->cover)) {
            unlink(public_path('uploads/' . $book->cover));
        }

        $book->delete();
        
        return redirect()->route('books.show');
    }
}
