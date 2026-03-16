import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';
import { StudentService, Student } from '../../services/student';

@Component({
  selector: 'app-student-form',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './student-form.html',
  styleUrl: './student-form.css'
})
export class StudentFormComponent implements OnInit {
  student: Student = {
    first_name: '',
    last_name: '',
    email: '',
    phone_number: '',
    date_of_birth: ''
  };
  isEditMode = false;
  studentId!: number;

  constructor(
    private studentService: StudentService,
    private route: ActivatedRoute,
    private router: Router
  ) { }

  ngOnInit(): void {
    this.studentId = this.route.snapshot.params['id'];
    if (this.studentId) {
      this.isEditMode = true;
      this.studentService.getStudent(this.studentId).subscribe(data => {
        this.student = data;
      });
    }
  }

  saveStudent(): void {
    if (this.isEditMode) {
      this.studentService.updateStudent(this.studentId, this.student).subscribe(() => {
        this.router.navigate(['/students']);
      });
    } else {
      this.studentService.createStudent(this.student).subscribe(() => {
        this.router.navigate(['/students']);
      });
    }
  }
}
