// SPDX-License-Identifier: Apache-2.0
import assert from "node:assert";
import { partitionMonth } from "./partition_month";

assert.strictEqual(partitionMonth(2026, 3), "2026-03");
assert.throws(() => partitionMonth(2026, 13), RangeError);
