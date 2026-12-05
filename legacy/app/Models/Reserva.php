<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Reserva extends Model
{
    protected $table = 'Reserva';

    protected $primaryKey = 'Id';

    public $timestamps = false;

    protected $casts = [
        'Fecha' => 'datetime',
        'Creado' => 'datetime',
        'Personas' => 'integer',
        'Estado' => 'integer',
    ];

    public function local()
    {
        return $this->belongsTo(Local::class, 'LocalId', 'Id');
    }

    public function comensales()
    {
        return $this->hasMany(Comensal::class, 'ReservaId', 'Id')->orderBy('Id');
    }

    public function getEstadoNombreAttribute()
    {
        $nombres = [
            1 => 'pendiente',
            2 => 'confirmada',
            3 => 'cancelada',
            4 => 'cancelada',
            5 => 'finalizada',
        ];

        return $nombres[$this->Estado] ?? null;
    }
}
