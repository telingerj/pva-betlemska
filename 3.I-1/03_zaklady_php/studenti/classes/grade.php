<?php

class Grade
{
    private $value = 1;
    public function __construct($value)
    {
        $this->value = $value;
    }

    public function GetValue()
    {
        return $this->value;
    }
}