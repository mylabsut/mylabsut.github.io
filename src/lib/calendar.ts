import site from '../data/site.json';
import manual from '../data/events.json';

export type Event = { id: string; title: string; date: string; end: string; time: string; place: string; details: string };
const TZ = 'Asia/Bangkok';
const text = (s = '') => s.replace(/\\n/gi, '\n').replace(/\\([,;\\])/g, '$1').replace(/<br\s*\/?>|<\/p>/gi, '\n').replace(/<a [^>]*href="([^"]+)"[^>]*>(.*?)<\/a>/gi, (_, u, t) => (t.includes(u) ? t : `${t} ${u}`)).replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').trim();

function when(v: string, params: string) {
  const [, y, m, d, H, M, , z] = v.match(/^(\d{4})(\d\d)(\d\d)(?:T(\d\d)(\d\d)(\d\d)(Z)?)?/)!;
  if (!H) return { date: `${y}-${m}-${d}`, time: '' };
  if (!z) return { date: `${y}-${m}-${d}`, time: `${H}:${M}${params.includes(TZ) ? '' : ' (local)'}` };
  const [date, time] = new Date(Date.UTC(+y, +m - 1, +d, +H, +M)).toLocaleString('sv-SE', { timeZone: TZ }).split(' ');
  return { date, time: time.slice(0, 5) };
}

export function parseIcs(ics: string): Event[] {
  const blocks = ics.replace(/\r?\n[ \t]/g, '').split('BEGIN:VEVENT').slice(1);
  return blocks.flatMap((block) => {
    const f: Record<string, [string, string]> = {};
    for (const line of block.split('END:VEVENT')[0].split(/\r?\n/)) {
      const m = line.match(/^([A-Z-]+)((?:;[^:]*)?):(.*)$/);
      if (m && !f[m[1]]) f[m[1]] = [m[3], m[2]];
    }
    if (!f.DTSTART || !f.UID || f.STATUS?.[0] === 'CANCELLED' || f.CLASS?.[0] === 'PRIVATE' || f['RECURRENCE-ID']) return [];
    const start = when(...f.DTSTART);
    let end = f.DTEND ? when(...f.DTEND).date : start.date;
    if (!start.time && end > start.date) end = new Date(Date.parse(end) - 864e5).toISOString().slice(0, 10); // all-day end is exclusive
    const title = text(f.SUMMARY?.[0]) || 'Event';
    const slug = title.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 50);
    const uid = f.UID[0].replace(/[^a-z0-9]/gi, '').slice(0, 6).toLowerCase();
    return [{ id: `${start.date}-${slug || 'event'}-${uid}`, title, date: start.date, end, time: start.time, place: text(f.LOCATION?.[0]), details: text(f.DESCRIPTION?.[0]) }];
  });
}

let cache: Promise<Event[]> | undefined;
export const getEvents = () => (cache ??= load());
async function load() {
  const all: Event[] = (manual as any[]).map((e, i) => ({ id: `${e.date}-event-${i}`, end: e.date, time: '', place: '', details: '', ...e }));
  for (const id of site.calendars) {
    try {
      const r = await fetch(`https://calendar.google.com/calendar/ical/${encodeURIComponent(id)}/public/basic.ics`, { signal: AbortSignal.timeout(15000) });
      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      all.push(...parseIcs(await r.text()));
    } catch (e) { console.warn(`Calendar not loaded: ${e}`); }
  }
  return all.sort((a, b) => a.date.localeCompare(b.date));
}
export const today = () => new Date().toLocaleDateString('sv-SE', { timeZone: TZ });
export const dateLabel = (e: Event) => {
  const f = (d: string) => new Date(`${d}T00:00:00Z`).toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });
  return e.end > e.date ? `${f(e.date)} – ${f(e.end)}` : f(e.date);
};
