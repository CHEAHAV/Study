<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta http-equiv="X-UA-Compatible" content="ie=edge">
    <title>Document</title>
</head>
<body>
    <h1>Student Information</h1>
    <table>
        <tr>
            <th>StudentName</th>
            <th>Sex</th>
            <th>BirthDate</th>
            <th>Address</th>
            <th>Telephone</th>
            <th>Height</th>
        </tr>
        @foreach ($students as $stu)
            <tr>
                <td>{{$stu -> StudentName}}</td>
                <td>{{$stu -> Sex}}</td>
                <td>{{$stu -> BirthDate}}</td>
                <td>{{$stu -> Address}}</td>
                <td>{{$stu -> Telephone}}</td>
                <td>{{$stu -> Height}}</td>
            </tr>
        @endforeach
    </table>
</body>
</html>