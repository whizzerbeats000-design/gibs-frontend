import test from "node:test";
import assert from "node:assert/strict";
import {
  filterScheduleDates,
  findScheduleRanges,
  suppressExpiredDatesInSummary,
} from "../../src/lib/scheduleDates.mjs";
import { suppressExpiredFaqAnswer, suppressExpiredSchedule } from "../../src/lib/suppressExpiredDates.ts";

const nov23 = new Date("2026-11-23T12:00:00.000Z");

test("expired sessions are removed from a mixed schedule", () => {
  const schedule = "Scheduled across centres: March 2–6 (Ibafo), Dec 7–11 (Ilorin)";
  assert.equal(filterScheduleDates(schedule, nov23), "Scheduled across centres: Dec 7–11 (Ilorin)");
});

test("current and future sessions remain visible, including cross-month ranges", () => {
  const schedule = "Nov 23–27 (Lagos), Nov 30–Dec 4 (Keffi), Dec 7–11 (Ilorin)";
  assert.equal(filterScheduleDates(schedule, nov23), schedule);
});

test("programme 111's December session survives schedule filtering", () => {
  assert.equal(suppressExpiredSchedule("Dec 7–11 (Ilorin)", nov23), "Dec 7–11 (Ilorin)");
});

test("contact guidance appears only when all known sessions have passed", () => {
  assert.match(suppressExpiredSchedule("March 2–6 (Ibafo)", nov23), /Contact GIBS/);
  assert.equal(suppressExpiredSchedule(undefined, nov23), "");
  assert.equal(suppressExpiredSchedule("Dates to be confirmed", nov23), "Dates to be confirmed");
});

test("summary keeps future dates and removes expired-only schedule clauses", () => {
  assert.match(suppressExpiredDatesInSummary("Course details. Scheduled across centres: Dec 7–11 (Ilorin).", nov23), /Dec 7–11/);
  assert.equal(suppressExpiredDatesInSummary("Course details. Scheduled across centres: March 2–6 (Ibafo).", nov23), "Course details.");
});

test("FAQ dates use the same parser and preserve future sessions", () => {
  const answer = "The scheduled 2026 calendar sessions are: March 2–6 (Ibafo), Dec 7–11 (Ilorin).";
  assert.match(suppressExpiredFaqAnswer(answer, nov23), /Dec 7–11/);
  assert.match(suppressExpiredFaqAnswer("Confirmed dates: March 2–6 (Ibafo).", nov23), /Contact GIBS/);
  assert.equal(findScheduleRanges("Nov 30–Dec 4 (Keffi)").length, 1);
});
