export interface ScheduleRange {
  start: Date;
  end: Date;
  text: string;
}
export function findScheduleRanges(value: unknown, defaultYear?: number): ScheduleRange[];
export function filterScheduleDates(schedule: unknown, now?: Date): string;
export function scheduleContactMessage(schedule: unknown, now?: Date): string;
export function suppressExpiredDatesInSummary(text: unknown, now?: Date): string;
export function suppressExpiredDatesInTagline(text: unknown, now?: Date): string;
