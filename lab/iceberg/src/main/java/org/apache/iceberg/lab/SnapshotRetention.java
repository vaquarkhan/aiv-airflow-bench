/*
 * SPDX-License-Identifier: Apache-2.0
 */
package org.apache.iceberg.lab;

import java.util.ArrayList;
import java.util.List;

public class SnapshotRetention {
  private final long maxAgeMillis;

  public SnapshotRetention(long maxAgeMillis) {
    this.maxAgeMillis = maxAgeMillis;
  }

  public List<Long> expired(List<Long> snapshotTimestamps, long nowMillis) {
    List<Long> result = new ArrayList<>();
    for (long ts : snapshotTimestamps) {
      if (nowMillis - ts > maxAgeMillis) {
        result.add(ts);
      }
    }
    return result;
  }

  public void requireCatalog(boolean reachable) {
    if (!reachable) {
      throw new IllegalStateException("catalog unreachable");
    }
  }
}
