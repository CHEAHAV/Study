<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sample Data Table</title>
    <style>
        table {
            width: 80%;
            margin: 20px auto;
            border-collapse: collapse;
            font-family: Arial, sans-serif;
        }
        th, td {
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }
        th {
            background-color: #f2f2f2;
            font-weight: bold;
        }
        tr:nth-child(even) {
            background-color: #f9f9f9;
        }
        tr:hover {
            background-color: #f5f5f5;
        }
    </style>
</head>
<body>
    <h1 style="text-align: center; font-family: Arial, sans-serif;">Sample Data</h1>
    <table>
        <thead>
            <tr>
                <th>ID</th>
                <th>NAME</th>
                <th>GENDER</th>
                <th>AGE</th>
                <th>FROM</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>1</td>
                <td>CHAN DARA</td>
                <td>Male</td>
                <td>25</td>
                <td>Phnom Penh</td>
            </tr>
            <tr>
                <td>2</td>
                <td>SOVAN VEHA</td>
                <td>Male</td>
                <td>30</td>
                <td>Kampot</td>
            </tr>
            <tr>
                <td>3</td>
                <td>DA MOROKORT</td>
                <td>Female</td>
                <td>22</td>
                <td>Kep</td>
            </tr>
            <tr>
                <td>4</td>
                <td>ROT NITA</td>
                <td>Female</td>
                <td>28</td>
                <td>Kampong Speu</td>
            </tr>
            <tr>
                <td>5</td>
                <td>HAN MOTANA</td>
                <td>Male</td>
                <td>35</td>
                <td>seim reab</td>
            </tr>
        </tbody>
    </table>
</body>
</html>