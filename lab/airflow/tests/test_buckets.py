# SPDX-License-Identifier: Apache-2.0
from lab.airflow.dags.buckets import bucket_0, bucket_1, bucket_2, bucket_3, bucket_4, bucket_5, bucket_6, bucket_7, bucket_8, bucket_9


def test_bucket_0():
    assert bucket_0([2, 0])["dropped"] == 1


def test_bucket_1():
    assert bucket_1([3, 0])["dropped"] == 1


def test_bucket_2():
    assert bucket_2([4, 0])["dropped"] == 1


def test_bucket_3():
    assert bucket_3([5, 0])["dropped"] == 1


def test_bucket_4():
    assert bucket_4([6, 0])["dropped"] == 1


def test_bucket_5():
    assert bucket_5([7, 0])["dropped"] == 1


def test_bucket_6():
    assert bucket_6([8, 0])["dropped"] == 1


def test_bucket_7():
    assert bucket_7([9, 0])["dropped"] == 1


def test_bucket_8():
    assert bucket_8([10, 0])["dropped"] == 1


def test_bucket_9():
    assert bucket_9([11, 0])["dropped"] == 1
