<?php

class Student
{
    private $name = "";
    private $surname = "";
    private $birth_date = "";
    private $subjects = [];
    private $grades = [];
    public function __construct($name, $surname, $birth_date)
    {
        $this->name = $name;
        $this->surname = $surname;
        $this->birth_date = $birth_date;
    }

    public function add_subject(Subject $s)
    {
        array_push($this->subjects, $s);
    }

    public function remove_subject(Subject $s)
    {
        for ($i = 0; $i < sizeof($this->subjects); $i++)
        {
            if ($this->subjects[$i] == $s)
            {
                array_splice($this->subjects, $i, 1);
                return;
            }
        }
    }

    public function has_subject(Subject $s)
    {
        for ($i = 0; $i < sizeof($this->subjects); $i++)
        {
            if ($this->subjects[$i] == $s)
            {
                return true;
            }
        }
        return false;
    }

    public function add_grade(Grade $g)
    {
        array_push($this->grades, $g);
    }

    public function calcuate_mean()
    {
        $s = 0;
        if (sizeof($this->grades) == 0)
        {
            return 0;
        }
        for ($i = 0; $i < sizeof($this->grades); $i++)
        {
            $s += $this->grades[$i]->GetValue();
        }
        return $s / sizeof($this->grades);
    }
}