import {
  filterScheduleDates,
  scheduleContactMessage,
  suppressExpiredDatesInSummary,
  suppressExpiredDatesInTagline,
} from "./scheduleDates.mjs";

export const EXPIRED_SCHEDULE_MESSAGE = "Contact GIBS for the current programme schedule.";
export const EXPIRED_FAQ_MESSAGE = "Contact GIBS for the current programme schedule and dates.";

export { suppressExpiredDatesInSummary, suppressExpiredDatesInTagline };

/** Retain current and future sessions; show contact guidance only when a
 * previously dated schedule has no sessions left. An absent schedule stays
 * absent, and unparseable descriptive text is preserved. */
export function suppressExpiredSchedule(schedule: string | undefined | null, now = new Date()): string {
  const filtered = filterScheduleDates(schedule, now);
  if (filtered) return filtered;
  return schedule?.trim() ? EXPIRED_SCHEDULE_MESSAGE : "";
}

/** FAQ copy is date-aware under the same parser used for visible schedules. */
export function suppressExpiredFaqAnswer(answer: string | undefined | null, now = new Date()): string {
  if (!answer?.trim()) return "";
  if (/\b(?:scheduled\s+20\d{2}\s+calendar\s+sessions|confirmed\s+dates?)\b/i.test(answer)) {
    const currentCalendarAnswer = answer.replace(/scheduled\s+2026\s+calendar\s+sessions/i, "scheduled 2027 calendar sessions");
    const filtered = filterScheduleDates(currentCalendarAnswer, now);
    return filtered || EXPIRED_FAQ_MESSAGE;
  }
  return answer;
}

export function scheduleContact(schedule: string | undefined | null, now = new Date()): string {
  return scheduleContactMessage(schedule, now);
}
