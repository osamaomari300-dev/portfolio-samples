<?php

namespace App\Http\Controllers;

use App\Models\Order;
use Illuminate\Http\Request;

class OrderController extends Controller
{
    /**
     * List open orders, newest first.
     */
    public function index()
    {
        $orders = Order::where('status', 'open')
            ->latest()
            ->paginate(15);

        return view('orders.index', compact('orders'));
    }

    /**
     * Store a new order after validating the request.
     */
    public function store(Request $request)
    {
        $validated = $request->validate([
            'customer_name' => 'required|string|max:100',
            'item'          => 'required|string|max:100',
            'quantity'      => 'required|integer|min:1|max:50',
            'notes'         => 'nullable|string|max:500',
        ]);

        $order = Order::create($validated + ['status' => 'open']);

        return redirect()
            ->route('orders.index')
            ->with('success', "Order #{$order->id} created.");
    }
}
