<?php

use App\Http\Controllers\Api\ReservaController;
use Illuminate\Support\Facades\Route;

/*
|--------------------------------------------------------------------------
| API Routes
|--------------------------------------------------------------------------
|
| Extracto. Estas rutas se cargan desde RouteServiceProvider con el
| prefijo "api" y el grupo de middleware "api".
|
*/

Route::get('/locales/{id}/reservas', [ReservaController::class, 'index']);
