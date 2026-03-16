import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';
import { EnrollmentService, Enrollment } from '../../services/enrollment';
import { StudentService, Student } from '../../services/student';
import { EventService, Event } from '../../services/event';

@Component({
  selector: 'app-enrollment-form',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './enrollment-form.html',
  styleUrl: './enrollment-form.css'
})
export class EnrollmentFormComponent implements OnInit {
  enrollment: Enrollment = { student: 0, event: 0, status: 'pending' };
  students: Student[] = [];
  events: Event[] = [];
  isEditMode = false;
  enrollmentId!: number;

  constructor(
    private enrollmentService: EnrollmentService,
    private studentService: StudentService,
    private eventService: EventService,
    private route: ActivatedRoute,
    private router: Router
  ) { }

  ngOnInit(): void {
    this.studentService.getStudents().subscribe(data => this.students = data);
    this.eventService.getEvents().subscribe(data => this.events = data);

    this.enrollmentId = this.route.snapshot.params['id'];
    if (this.enrollmentId) {
      this.isEditMode = true;
      this.enrollmentService.getEnrollment(this.enrollmentId).subscribe(data => {
        this.enrollment = data;
      });
    }
  }

  saveEnrollment(): void {
    if (this.isEditMode) {
      this.enrollmentService.updateEnrollment(this.enrollmentId, this.enrollment).subscribe(() => {
        this.router.navigate(['/enrollments']);
      });
    } else {
      this.enrollmentService.createEnrollment(this.enrollment).subscribe(() => {
        this.router.navigate(['/enrollments']);
      });
    }
  }
}
