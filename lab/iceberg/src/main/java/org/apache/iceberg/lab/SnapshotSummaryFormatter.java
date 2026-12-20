/*
 * SPDX-License-Identifier: Apache-2.0
 */
package org.apache.iceberg.lab;

import java.util.Map;
import java.util.TreeMap;

public class SnapshotSummaryFormatter {
  public String format(Map<String, String> summary) {
    StringBuilder out = new StringBuilder();
    for (Map.Entry<String, String> entry : new TreeMap<>(summary).entrySet()) {
      if (out.length() > 0) {
        out.append(", ");
      }
      out.append(entry.getKey()).append('=').append(entry.getValue());
    }
    return out.toString();
  }
}
