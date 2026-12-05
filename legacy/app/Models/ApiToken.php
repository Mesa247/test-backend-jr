<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class ApiToken extends Model
{
    protected $table = 'ApiToken';

    protected $primaryKey = 'Id';

    public $timestamps = false;

    protected $hidden = [
        'Token',
    ];

    public function local()
    {
        return $this->belongsTo(Local::class, 'LocalId', 'Id');
    }
}
