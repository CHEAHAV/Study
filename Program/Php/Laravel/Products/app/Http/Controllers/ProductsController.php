<?php
namespace  App\Http\Controllers;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class ProductsController extends Controller{
    public function database()
    {
        $products = DB::table("tb_products")->get();
        return view('products.index', ['products' => $products]);
    }
    
    
}