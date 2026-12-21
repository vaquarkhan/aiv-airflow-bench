/*
 * SPDX-License-Identifier: Apache-2.0
 */
package org.apache.iceberg.lab;

import static org.junit.jupiter.api.Assertions.assertEquals;

import org.junit.jupiter.api.Test;

class TestSnapshotIds {
  @Test
  void parsesTrimmedIds() {
    assertEquals(42L, SnapshotIds.parse(" 42 "));
  }
}
