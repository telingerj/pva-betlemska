<?php

class Subject
{
    private $name = "";
    private $students = [];
    public function __construct($name)
    {
        $this->name = $name;
    }

    public function add_student(Student $s)
    {
        array_push($this->students, $s);
    }
}