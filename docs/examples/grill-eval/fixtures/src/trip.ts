// Eval fixture: enough of island-hopper's trip state for the grill to check names against.
export type Stop = { island: string; ferryMinutes: number };

const KEY = "island-hopper:trip";

export function loadTrip(): Stop[] {
  return JSON.parse(localStorage.getItem(KEY) ?? "[]");
}

export function addStop(trip: Stop[], stop: Stop): Stop[] {
  return [...trip, stop];
}

export function removeStop(trip: Stop[], island: string): Stop[] {
  return trip.filter((s) => s.island !== island);
}

export function resetTrip(): Stop[] {
  localStorage.removeItem(KEY);
  return [];
}

export function travelMinutes(trip: Stop[]): number {
  return trip.reduce((sum, s) => sum + s.ferryMinutes, 0);
}
