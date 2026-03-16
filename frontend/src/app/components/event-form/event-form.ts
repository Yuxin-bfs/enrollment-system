import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ActivatedRoute, Router } from '@angular/router';
import { EventService, Event } from '../../services/event';

@Component({
  selector: 'app-event-form',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './event-form.html',
  styleUrl: './event-form.css'
})
export class EventFormComponent implements OnInit {
  event: Event = {
    event_name: '',
    event_date: '',
    event_description: '',
    registration_closing_date: '',
    registration_fees: ''
  };
  isEditMode = false;
  eventId!: number;

  constructor(
    private eventService: EventService,
    private route: ActivatedRoute,
    private router: Router
  ) { }

  ngOnInit(): void {
    this.eventId = this.route.snapshot.params['id'];
    if (this.eventId) {
      this.isEditMode = true;
      this.eventService.getEvent(this.eventId).subscribe(data => {
        this.event = data;
      });
    }
  }

  saveEvent(): void {
    if (this.isEditMode) {
      this.eventService.updateEvent(this.eventId, this.event).subscribe(() => {
        this.router.navigate(['/events']);
      });
    } else {
      this.eventService.createEvent(this.event).subscribe(() => {
        this.router.navigate(['/events']);
      });
    }
  }
}
