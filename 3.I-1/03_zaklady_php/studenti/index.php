<?php

require("classes/student.php");
require("classes/grade.php");
require("classes/subject.php");

$s = new Student("Jakub", "Novotný", "4.5.2009");
$su = new Subject("PVA");
$s->add_subject($su);
$su->add_student($s);

$g1 = new Grade(1);
$g2 = new Grade(2);
$g3 = new Grade(3);

$s->add_grade($g1);
$s->add_grade($g2);
$s->add_grade($g3);

echo $s->calcuate_mean();
