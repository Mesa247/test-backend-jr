<?php

namespace App\Http\Controllers\Api;

use App\Http\Controllers\Controller;
use App\Models\ApiToken;
use App\Models\Local;
use App\Models\Reserva;
use Carbon\Carbon;
use Illuminate\Http\Request;

class ReservaController extends Controller
{
    /**
     * Reservas de un local para un día. Lo consume el Libro.
     *
     * GET /api/locales/{id}/reservas?fecha=YYYY-MM-DD
     */
    public function index(Request $request, $id)
    {
        $token = $request->bearerToken();

        $apiToken = ApiToken::where('Token', $token)
            ->where('Activo', 1)
            ->first();

        if (!$token || !$apiToken) {
            return response()->json(['error' => 'No autorizado'], 401);
        }

        $local = Local::find($id);

        if (!$local) {
            return response()->json(['error' => 'Local no encontrado']);
        }

        $fecha = $request->input('fecha', Carbon::now()->toDateString());

        $reservas = Reserva::where('LocalId', $id)
            ->whereDate('Fecha', $fecha)
            ->orderBy('Fecha')
            ->get();

        $estados = [
            1 => 'pendiente',
            2 => 'confirmada',
            3 => 'cancelada',
            5 => 'completada',
        ];

        $data = [];

        foreach ($reservas as $reserva) {
            $comensales = [];

            foreach ($reserva->comensales as $comensal) {
                $comensales[] = [
                    'nombre' => $comensal->Nombre,
                    'email' => $comensal->Email,
                    'alergias' => $comensal->Alergias,
                ];
            }

            $data[] = [
                'id' => $reserva->Id,
                'hora' => $reserva->Fecha->format('H:i'),
                'personas' => $reserva->Personas,
                'estado' => $estados[$reserva->Estado] ?? $reserva->estado_nombre,
                'total' => number_format($reserva->Total, 2, '.', ''),
                'contacto' => [
                    'nombre' => $reserva->NombreContacto,
                    'telefono' => $reserva->TelefonoContacto,
                ],
                // compat app v2
                'local' => $reserva->local->Nombre,
                'comensales' => $comensales,
            ];
        }

        return response()->json([
            'local' => $local->Nombre,
            'fecha' => $fecha,
            'total_reservas' => count($data),
            'reservas' => $data,
        ]);
    }
}
