<?php

use App\Http\Controllers\OrderController;
use Illuminate\Support\Facades\Route;

// Orders CRUD for the Sana Cafe demo.
Route::get('/orders', [OrderController::class, 'index'])->name('orders.index');
Route::post('/orders', [OrderController::class, 'store'])->name('orders.store');
