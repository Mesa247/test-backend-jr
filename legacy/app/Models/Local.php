<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Local extends Model
{
    protected $table = 'Local';

    protected $primaryKey = 'Id';

    public $timestamps = false;

    protected $casts = [
        'Activo' => 'boolean',
    ];

    public function reservas()
    {
        return $this->hasMany(Reserva::class, 'LocalId', 'Id');
    }
}
