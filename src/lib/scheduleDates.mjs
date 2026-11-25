/** Shared schedule date handling for React and the static SEO generator.
 * Catalogue date lists without an explicit year use the published calendar
 * year (2026). A date range is current through its final day, UTC inclusive.
 */
const MONTHS = new Map([
  ...["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
    .map((month, index) => [month, index]),
  ["january", 0], ["february", 1], ["march", 2], ["april", 3],
  ["june", 5], ["july", 6], ["august", 7], ["september", 8],
  ["october", 9], ["november", 10], ["december", 11],
]);

const DATE_RANGE = /\b(January|Jan\.?|February|Feb\.?|March|Mar\.?|April|Apr\.?|May|June|Jun\.?|July|Jul\.?|August|Aug\.?|September|Sept?\.?|October|Oct\.?|November|Nov\.?|December|Dec\.?)\s+(\d{1,2})(?:\s*(?:–|—|-|to)\s*(?:(January|Jan\.?|February|Feb\.?|March|Mar\.?|April|Apr\.?|May|June|Jun\.?|July|Jul\.?|August|Aug\.?|September|Sept?\.?|October|Oct\.?|November|Nov\.?|December|Dec\.?)\s*)?(\d{1,2}))?(?:,?\s+(20\d{2}))?/gi;

function monthIndex(value) {
  return MONTHS.get(value.toLowerCase().replace(/\.$/, "").replace(/^sept$/, "sep"));
}

export function findScheduleRanges(value, defaultYear = 2026) {
  if (typeof value !== "string" || !value.trim()) return [];
  const ranges = [];
  DATE_RANGE.lastIndex = 0;
  for (const match of value.matchAll(DATE_RANGE)) {
    const month = monthIndex(match[1]);
    const startDay = Number(match[2]);
    const endMonth = match[3] ? monthIndex(match[3]) : month;
    const endDay = Number(match[4] || match[2]);
    const year = Number(match[5] || defaultYear);
    if (month === undefined || endMonth === undefined) continue;
    let endYear = year;
    if (endMonth < month) endYear += 1;
    const start = new Date(Date.UTC(year, month, startDay));
    const end = new Date(Date.UTC(endYear, endMonth, endDay, 23, 59, 59, 999));
    if (start.getUTCMonth() !== month || start.getUTCDate() !== startDay || end.getUTCMonth() !== endMonth || end.getUTCDate() !== endDay) continue;
    ranges.push({ start, end, text: match[0] });
  }
  return ranges;
}

export function filterScheduleDates(schedule, now = new Date()) {
  if (typeof schedule !== "string" || !schedule.trim()) return "";
  if (!findScheduleRanges(schedule).length) return schedule;
  const today = Date.UTC(now.getUTCFullYear(), now.getUTCMonth(), now.getUTCDate());
  const colon = schedule.indexOf(":");
  const prefix = colon >= 0 ? schedule.slice(0, colon + 1).trim() : "";
  const dateList = colon >= 0 ? schedule.slice(colon + 1) : schedule;
  const sessions = dateList.split(/,\s*/);
  const hasSessions = sessions.some((part) => findScheduleRanges(part).length);
  if (!hasSessions) return schedule;
  const upcoming = sessions.filter((part) => {
    const ranges = findScheduleRanges(part);
    return !ranges.length || ranges.some((range) => range.end.getTime() >= today);
  });
  const body = upcoming.join(", ").replace(/\s{2,}/g, " ").replace(/[;,\s]+$/, "").trim();
  return body ? `${prefix ? `${prefix} ` : ""}${body}`.trim() : "";
}

export function scheduleContactMessage(schedule, now = new Date()) {
  if (typeof schedule !== "string" || !schedule.trim()) return "";
  const ranges = findScheduleRanges(schedule);
  if (!ranges.length) return schedule;
  return filterScheduleDates(schedule, now) || "Contact GIBS for the current programme schedule.";
}

export function suppressExpiredDatesInSummary(text, now = new Date()) {
  if (typeof text !== "string" || !text.trim()) return "";
  return text.replace(/\s+(Scheduled across.*|Dates:.*)$/i, (segment) => {
    const filtered = filterScheduleDates(segment, now);
    return filtered === segment.trim() ? segment : filtered ? ` ${filtered}` : "";
  }).replace(/\.\./g, ".").trim();
}

export function suppressExpiredDatesInTagline(text, now = new Date()) {
  if (typeof text !== "string" || !text.trim()) return "";
  const dotIndex = text.lastIndexOf("·");
  if (dotIndex < 1) return text.trim();
  const prefix = text.slice(0, dotIndex).trim();
  const datePart = text.slice(dotIndex + 1).trim();
  const filtered = filterScheduleDates(datePart, now);
  if (!findScheduleRanges(datePart).length) return text.trim();
  return filtered ? `${prefix} · ${filtered}` : prefix;
}
