/*
 * SPDX-License-Identifier: Apache-2.0
 */
package org.apache.iceberg.lab;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.util.List;
import org.junit.jupiter.api.Test;

class TestSnapshotRetention {
  @Test
  void expiresOnlyOldSnapshots() {
    SnapshotRetention retention = new SnapshotRetention(1000L);
    assertEquals(List.of(1L), retention.expired(List.of(1L, 5000L), 5500L));
  }

  private final SnapshotRetention retention = new SnapshotRetention(1000L);

  @Test
  void countsExpiredSnapshots() {
    retention.expiredCount(List.of(1L, 5000L), 5500L);
  }
}
