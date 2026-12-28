// SPDX-License-Identifier: Apache-2.0
export function partitionMonth(year: number, month: number): string {
  if (!Number.isInteger(month) || month < 1 || month > 12) {
    throw new RangeError("month must be between 1 and 12");
  }
  return `${year}-${String(month).padStart(2, "0")}`;
}
