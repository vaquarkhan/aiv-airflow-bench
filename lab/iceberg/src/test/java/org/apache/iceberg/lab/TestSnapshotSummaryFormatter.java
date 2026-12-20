/*
 * SPDX-License-Identifier: Apache-2.0
 */
package org.apache.iceberg.lab;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.Map;
import org.junit.jupiter.api.Test;

class TestSnapshotSummaryFormatter {
  @Test
  void formatsSortedEntries() {
    assertEquals("a=1, b=2", new SnapshotSummaryFormatter().format(Map.of("b", "2", "a", "1")));
  }
}
