"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục autofix: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_o_to_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("AF01")
    q.enqueue("AF02")
    q.enqueue("AF03")

    assert q.roi_hang("AF03") is True
    assert q.to_list() == ["AF01", "AF02"]
    assert q.size() == 2

    # Kiểm tra tail đã cập nhật đúng về AF02 chưa bằng cách thêm mới
    q.enqueue("AF04")
    assert q.to_list() == ["AF01", "AF02", "AF04"]


def test_roi_o_to_dau_hang():
    q = LinkedQueue()
    q.enqueue("AF01")
    q.enqueue("AF02")
    q.enqueue("AF03")

    assert q.roi_hang("AF01") is True
    assert q.to_list() == ["AF02", "AF03"]
    assert q.size() == 2
    assert q.peek() == "AF02"