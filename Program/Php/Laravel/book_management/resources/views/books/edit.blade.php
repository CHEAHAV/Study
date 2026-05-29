<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.6/dist/css/bootstrap.min.css" rel="stylesheet"
        integrity="sha384-4Q6Gf2aSP4eDXB8Miphtr37CMZZQ5oXLH2yaXMJ2w8e2ZtHTl7GptT4jmndRuHDT" crossorigin="anonymous">
</head>

<body>

    <div class="container my-5">
        <div>
            <h1>Create Book</h1>
        </div>
        <form action="{{route('books.update', $book->id)}}" method="POST" enctype="multipart/form-data">
            @csrf

            <div class="form-group mb-3">
                <input type="text" class="form-control" name="title" placeholder="Title" value="{{$book->title}}">
                @error('title')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group mb-3">
                <input type="text" class="form-control" name="slug" placeholder="Slug" value="{{$book->slug}}">
                @error('slug')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group mb-3">
                <textarea name="description" class="form-control"
                    placeholder="Description">{{$book->description}}</textarea>
                @error('description')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>

            <div class="form-group mb-3">
                <input type="file" name="cover" class="form-control" placeholder="Cover" value="{{$book->cover}}">
                @error('cover')
                    <span class="text-danger">{{$message}}</span>
                @enderror
            </div>
            <div class="form-group mb-3">
                <img src="{{asset("uploads/" . $book->cover)}}" width="100px" alt="">
            </div>

            <div class="form-group mb-3">
                <button type="submit" class="btn btn-primary">Update Book</button>
            </div>
        </form>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.6/dist/js/bootstrap.bundle.min.js"
        integrity="sha384-j1CDi7MgGQ12Z7Qab0qlWQ/Qqz24Gc6BM0thvEMVjHnfYGF0rmFCozFSxQBxwHKO"
        crossorigin="anonymous"></script>
</body>

</html>