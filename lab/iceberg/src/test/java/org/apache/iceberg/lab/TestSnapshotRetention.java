/*
 * SPDX-License-Identifier: Apache-2.0
 */
package org.apache.iceberg.lab;

import static org.junit.jupiter.api.Assertions.assertTrue;

import java.util.List;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

class TestSnapshotRetention {
  @ParameterizedTest(
      name = "age {0}")
  @ValueSource(
      longs = {
        100L,
        200L})
  void keepsRecentSnapshots(long age) {
    assertTrue(new SnapshotRetention(1000L).expired(List.of(5000L - age), 5000L).isEmpty());
  }
}
