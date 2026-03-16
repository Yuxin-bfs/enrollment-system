import { Routes } from '@angular/router';
import { EventListComponent } from './components/event-list/event-list';
import { EventFormComponent } from './components/event-form/event-form';
import { StudentListComponent } from './components/student-list/student-list';
import { StudentFormComponent } from './components/student-form/student-form';
import { EnrollmentListComponent } from './components/enrollment-list/enrollment-list';
import { EnrollmentFormComponent } from './components/enrollment-form/enrollment-form';

export const routes: Routes = [
    // Default redirect
    { path: '', redirectTo: '/events', pathMatch: 'full' },

    // Event routes
    { path: 'events', component: EventListComponent },
    { path: 'events/new', component: EventFormComponent },
    { path: 'events/edit/:id', component: EventFormComponent },

    // Student routes
    { path: 'students', component: StudentListComponent },
    { path: 'students/new', component: StudentFormComponent },
    { path: 'students/edit/:id', component: StudentFormComponent },

    // Enrollment routes
    { path: 'enrollments', component: EnrollmentListComponent },
    { path: 'enrollments/new', component: EnrollmentFormComponent },
    { path: 'enrollments/edit/:id', component: EnrollmentFormComponent },
];