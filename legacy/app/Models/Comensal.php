<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Comensal extends Model
{
    protected $table = 'Comensal';

    protected $primaryKey = 'Id';

    public $timestamps = false;

    public function reserva()
    {
        return $this->belongsTo(Reserva::class, 'ReservaId', 'Id');
    }
}
