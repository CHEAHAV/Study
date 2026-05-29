<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Student extends Model
{
    protected $fillable = [
        'StudentName',
        'Sex',
        'BirthDate',
        'Address',
        'Telephone',
        'Height',
    ];
    protected $casts = [
        'StudentName' => 'string',
        'Sex' => 'string',
        'BirthDate' => 'date',
        'Address' => 'string',
        'Telephone' => 'string',
        'Height' => 'float',
    ];
}
