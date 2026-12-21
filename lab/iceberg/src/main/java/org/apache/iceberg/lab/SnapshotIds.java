package org.apache.iceberg.lab;

public final class SnapshotIds {
  private SnapshotIds() {}

  public static long parse(String value) {
    return Long.parseLong(value.trim());
  }
}
