<?php
// File: app/Http/Controllers/BookController.php
namespace App\Http\Controllers;

use App\Models\Book;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;

class BookController extends Controller
{
    public function index()
    {
        $books = Book::with('user')->get();
        return view('books.index', compact('books'));
    }

    public function create()
    {
        return view('books.create');
    }

    public function store(Request $request)
    {
        $request->validate([
            'title' => 'required|string|max:255',
            'author' => 'required|string|max:255',
        ]);

        Auth::user()->books()->create($request->only(['title', 'author']));
        return redirect()->route('books.index')->with('success', 'Book created successfully');
    }

    public function edit(Book $book)
    {
        if (Auth::user()->can('update-book', $book)) {
            return view('books.edit', compact('book'));
        }
        return redirect()->route('books.index')->with('error', 'Unauthorized');
    }

    public function update(Request $request, Book $book)
    {
        if (Auth::user()->can('update-book', $book)) {
            $request->validate([
                'title' => 'required|string|max:255',
                'author' => 'required|string|max:255',
            ]);
            $book->update($request->only(['title', 'author']));
            return redirect()->route('books.index')->with('success', 'Book updated successfully');
        }
        return redirect()->route('books.index')->with('error', 'Unauthorized');
    }

    public function destroy(Book $book)
    {
        if (Auth::user()->can('delete-book')) {
            $book->delete();
            return redirect()->route('books.index')->with('success', 'Book deleted successfully');
        }
        return redirect()->route('books.index')->with('error', 'Unauthorized');
    }
}