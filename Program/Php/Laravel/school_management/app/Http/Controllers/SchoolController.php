<?php

namespace App\Http\Controllers;

use Illuminate\Auth\Events\Validated;
use Illuminate\Http\Request;
use App\Models\School;

class SchoolController extends Controller
{
    function create(){
        return view('schools.create');
    }

    function create_submit(Request $request){
       $request->validate([
        'code' => 'required|string|max:100|unique:schools,code',
        'name' => 'required|string|max:100',
        'gender' => 'required|string|max:10|in:Male,Female,Other',
        'address' => 'nullable|string|max:100',
        'course' => 'required|string|max:50',
        'start_time' => 'required|date_format:H:i',
        'end_time' => 'required|date_format:H:i',
        'price' => 'required|numeric|min:0',
        'day' => 'required|string|max:100',
        'phone' => 'required|string|max:50',
        'photo' => 'required|image|mimes:jpg,jpeg,png,gif|max:4096',
        'start_course' => 'required|date_format:Y-m-d\TH:i',
        'end_course' => 'required|date_format:Y-m-d\TH:i|after:start_course',
        'place' => 'required|string|max:100',
    ]);

        $stu = new School();

        $stu->code = $request->code;
        $stu->name = $request->name;
        $stu->gender = $request->gender;
        $stu->address = $request->address;
        $stu->course = $request->course;
        $stu->start_time = $request->start_time;
        $stu->end_time = $request->end_time;
        $stu->price = $request->price;
        $stu->day = $request->day;
        $stu->phone = $request->phone;

        $extension = $request->file('photo')->extension();
        $filename = date('YmdHis') . '.' . $extension;
        $request->file('photo')->move(public_path('uploads/'), $filename);
        $stu->photo = $filename;
        
        $stu->start_course = $request->start_course;
        $stu->end_course = $request->end_course;
        $stu->place = $request->place;

        $stu->save();
        return redirect()->route('schools.show');

    }

    public function show()
    {
        $students = School::orderBy('id', 'asc')->get();
        return view('schools.show', compact('students'));
    }

    public function update($id){
        $stu = School::where('id', $id)->first();
        return view('schools.update',compact('stu'));
    }

    public function update_submit($id, Request $request){
        $stu = School::where('id', $id)->first();
        
        $request-> validate([
            'code' => 'required|string|max:100|unique:schools,code',
        'name' => 'required|string|max:100',
        'gender' => 'required|string|max:10|in:Male,Female,Other',
        'address' => 'nullable|string|max:100',
        'course' => 'required|string|max:50',
        'start_time' => 'required|date_format:H:i',
        'end_time' => 'required|date_format:H:i',
        'price' => 'required|numeric|min:0',
        'day' => 'required|string|max:100',
        'phone' => 'required|string|max:50',
        'photo' => 'required|image|mimes:jpg,jpeg,png,gif|max:4096',
        'start_course' => 'required|date_format:Y-m-d\TH:i',
        'end_course' => 'required|date_format:Y-m-d\TH:i|after:start_course',
        'place' => 'required|string|max:100',
        ]);

        if ($request->hasFile('photo')) {
            $request->validate([
                'photo' => 'required|image|mimes:jpg,jpeg,png,gif|max:4096',
            ]);
            if (file_exists(public_path('uploads/' . $stu->photo)) and !empty($stu->photo)) {
                unlink(public_path('uploads/' . $stu->photo));
            }
            $extension = $request->file('photo')->extension();
            $filename = date('YmdHis') . '.' . $extension;
            $request->file('photo')->move(public_path('uploads/'), $filename);
        }

        $stu->code = $request->code;
        $stu->name = $request->name;
        $stu->gender = $request->gender;
        $stu->address = $request->address;
        $stu->course = $request->course;
        $stu->start_time = $request->start_time;
        $stu->end_time = $request->end_time;
        $stu->price = $request->price;
        $stu->day = $request->day;
        $stu->phone = $request->phone;
        $stu->photo = $filename;
        $stu->start_course = $request->start_course;
        $stu->end_course = $request->end_course;
        $stu->place = $request->place;  
        
        $stu->update();
        return redirect()->route('schools.show');
    }

    public function delete($id){
        $stu = School::where('id',$id)->first();
                
        if (file_exists(public_path('uploads/' . $stu->photo)) and !empty($stu->photo)) {
            unlink(public_path('uploads/' . $stu->photo));
        }
        $stu->delete();
        $stu = redirect()->route('schools.show');
    }
}
